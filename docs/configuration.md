# Configuration

The baseline needs no environment file. Use shell variables for source overrides and keep credentials out of version control.

## Precedence

The Python launcher reads its process environment. Compose interpolates shell values ahead of its local `.env` defaults. Python-only settings such as `TEST_HOOK` must be exported. An explicit artifact skips the reference build.

## Options

| Variable | Default | Effect |
| --- | --- | --- |
| `UI_PORT` | `32400` | Change the development or release UI port on loopback. |
| `SERVER_IMAGE` | Pinned Plex image | Replace the entire reference for a compatibility run. |
| `HARNESS_PROJECT` | `dev` or a random test suffix | Select a project using lowercase letters and digits. Reserve `dev` for interactive use and avoid `build`. |
| `KEEP_ON_FAILURE` | Unset | Set to `1` to keep a failed source test. |
| `TEST_HOOK` | Built-in assertions | Path to a self-contained Python file copied to the runner. |
| `COMPOSE_OVERRIDE` | Unset | Merge a second Compose file defining the integration. |
| `PLEX_CLAIM` | Unset | One-time enrollment value for interactive setup only. |
| `PLEX_TOKEN` | Unset | Separate runtime token for a disposable claimed server. |

## Examples

Start a sandbox on an alternate port in PowerShell.

```powershell
$env:UI_PORT = "18090"
python harness.py up
python harness.py down
Remove-Item Env:UI_PORT
```

For a controlled version check, start from this known pin and change the entire value to the candidate tag and digest.

```bash
SERVER_IMAGE='plexinc/pms-docker:1.43.6.11212-fa660d0cd@sha256:78be67b5a53da4ca21c9c78614486b9e54a39715f2c4eb558b451c7ff49e02ff' python harness.py test
```

See [extension development](development.md) for artifact and test settings and [troubleshooting](troubleshooting.md) for failed projects.

## Credentials

PMS runs unclaimed. The runner and integration share its network namespace and must use loopback. Do not publish the server to the LAN. For optional enrollment only, set PLEX_CLAIM and PLEX_TOKEN from an isolated test account before up. Enrollment temporarily allows outbound traffic for the official server. Unset the claim immediately afterward. Keep the runtime token separate. This optional path was not exercised. Never use production credentials. Do not upload `runtime/` or unsanitized server logs.
