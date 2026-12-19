# plex integration harness

Run a disposable real server with synthetic media. Requires Docker Compose v2 or newer with Linux containers, Python 3.12 and Git. Use GNU Make or call Python directly. On Windows, mingw32-make works too.

```sh
make test
```

The external exporter reads two movies through PMS and writes a rating-key to filename map. The assertion first rejects a missing export with the integration absent, then compares the real export against independently discovered files. The version-specific library adapter in bootstrap/seed.py uses the Plex Movie scanner and tv.plex.agents.movie. The legacy scanner pairing returned 400. No webhook coverage.

PMS runs unclaimed. The runner and integration share its network namespace and must use loopback. Do not publish the server to the LAN. For optional enrollment only, set PLEX_CLAIM and PLEX_TOKEN from an isolated test account before up. Enrollment temporarily allows outbound traffic for the official server. Unset the claim immediately afterward. Keep the runtime token separate. This optional path was not exercised.

## Operation

| Make | Direct command | Purpose |
| --- | --- | --- |
| make up | python harness.py up | Build, generate media, start and provision dev |
| make seed | python harness.py seed | Reconcile and scan the running project |
| make test | python harness.py test | Fresh end-to-end scenario and automatic cleanup |
| make logs | python harness.py logs | Show allowlisted server event keywords |
| make down | python harness.py down | Stop dev and retain volumes |
| make reset | python harness.py reset | Delete only this project's volumes and generated state |
| make verify | python harness.py verify | Run two disposable tests concurrently |

Host UI on up: http://127.0.0.1:32400/web. Override UI_PORT to avoid conflicts. The fixed TCP relay publishes only loopback. Disposable tests publish no ports. Inside Compose use http://127.0.0.1:32400. Runtime traffic stays on the internal project network. Image and dependency downloads require internet access. Never mount your own library or configuration.

 Use only disposable credentials. Set KEEP_ON_FAILURE=1 to preserve a failed test. The printed project begins with plexharness. Set HARNESS_PROJECT to its suffix (for example t0123456789) for logs and reset. Test names are disposable, so never reuse an existing stateful project name. Reports remain under reports/<suffix>. The log filter keeps event keywords only to avoid persisting URLs or credentials.

## Replace the reference

PowerShell from this checkout

```powershell
$env:COMPOSE_OVERRIDE = "compose.example.yaml"
$env:TEST_HOOK = "reference/check.py"
python harness.py test
```

Copy compose.example.yaml and override the integration service's image, entrypoint and command to run your own one-shot exporter. Compose resolves build contexts and relative mounts from this checkout. Keep the network settings, SERVER_URL and /client volume. Exit zero after writing /client/result.json. The example writes an extra marker to demonstrate replacement.

TEST_HOOK is a self-contained Python file copied into the isolated runner. Read SERVER_URL from the environment, /manifest.json for expected paths and /client/input.json for expected IDs and token (empty for unclaimed PMS, optional PLEX_TOKEN in the environment). Exit nonzero on a failed assertion. A custom hook owns its checks and replaces the built-in controls. Unset overrides to restore the baseline.

## Compatibility and sources

Default image `plexinc/pms-docker:1.43.6.11212-fa660d0cd@sha256:78be67b5a53da4ca21c9c78614486b9e54a39715f2c4eb558b451c7ff49e02ff`. Set SERVER_IMAGE to another full image reference for compatibility testing. Reset before switching versions. The adapter and build target are specific to PMS XML API. Fixture generation uses digest-pinned mwader/static-ffmpeg 9.0.2-1 and ffprobe. See fixtures/manifest.json for the expected paths.

[Upstream reference](https://github.com/plexinc/pms-docker). Plex software remains under Plex's terms. No server binaries, database snapshots or external harness code are committed. See VALIDATION.md for tested coverage.

## GitHub releases

A pushed stable tag such as `v1.2.3` builds and tests the Linux amd64 harness image, pushes `ghcr.io/<owner>/plex-test-harness:v1.2.3` using the workflow token, and creates or updates the GitHub release. The package path follows the actual repository name in lowercase. The release asset pins the pushed digest. The official media server is pulled separately.

Download **docker-compose.yml** into an empty directory. Docker Compose v2 with the wait command or newer is required. For a private package, sign in to GHCR with read access first. No .env file or source checkout is required. Run these commands in order and check that seed exits successfully.

```sh
docker compose up -d
docker compose wait seed
docker compose run --rm --no-deps check
```

Open http://127.0.0.1:32400/web or set UI_PORT before starting. Plex uses unclaimed mode. Use `docker compose down` to stop or `docker compose down -v` to reset this sandbox. Use a different Compose project name for concurrent copies.

To test packaging locally from source, run `python release.py test plex-test-harness:local`. This builds the image, runs the packaged scenario on a temporary Compose project, then removes its containers and volumes. The local image and dist/docker-compose.yml remain available.
