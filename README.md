<!-- Logo -->
<h1 align="center">Plex Test Harness</h1>

<!-- Tagline -->
<h4 align="center">Check a movie inventory exporter against an unclaimed Plex Media Server.</h4>

<!-- Badges -->
[![Issues](https://img.shields.io/github/issues/willtheorangeguy/plex-test-harness)](https://github.com/willtheorangeguy/plex-test-harness/issues)
[![Pull requests](https://img.shields.io/github/issues-pr/willtheorangeguy/plex-test-harness)](https://github.com/willtheorangeguy/plex-test-harness/pulls)
[![License](https://img.shields.io/github/license/willtheorangeguy/plex-test-harness)](LICENSE.md)
[![Release](https://img.shields.io/github/v/release/willtheorangeguy/plex-test-harness)](https://github.com/willtheorangeguy/plex-test-harness/releases/latest)
[![integration](https://github.com/willtheorangeguy/plex-test-harness/actions/workflows/integration.yml/badge.svg)](https://github.com/willtheorangeguy/plex-test-harness/actions/workflows/integration.yml)
[![release](https://github.com/willtheorangeguy/plex-test-harness/actions/workflows/release.yml/badge.svg)](https://github.com/willtheorangeguy/plex-test-harness/actions/workflows/release.yml)
[![docs](https://github.com/willtheorangeguy/plex-test-harness/actions/workflows/docs.yml/badge.svg)](https://github.com/willtheorangeguy/plex-test-harness/actions/workflows/docs.yml)
[![docs-lint](https://github.com/willtheorangeguy/plex-test-harness/actions/workflows/docs-lint.yml/badge.svg)](https://github.com/willtheorangeguy/plex-test-harness/actions/workflows/docs-lint.yml)

<!-- Nav -->
[Key features](#key-features) · [Installation](#installation) · [Usage](#usage) · [Documentation](#documentation) · [Support](#support) · [Contributing](#contributing) · [License](#license)

## Key Features

- Export both rating keys and file names without claiming PMS.
- Generate two H.264 movies with FFmpeg.
- Replace the exporter and its assertions from a source checkout.
- Run two disposable projects concurrently with `python harness.py verify`.

## Installation

In an empty directory with Docker running Linux containers and Compose v2.20 or newer, download the pinned release stack.

```bash
curl -fL https://github.com/willtheorangeguy/plex-test-harness/releases/download/v1.0.0/docker-compose.yml -o docker-compose.yml
```

## Usage

```bash
docker compose up -d
docker compose wait seed
docker compose run --rm --no-deps check
```

PMS issues a rating key for each clip. The exporter reads the first media part for each video and writes the basename under that key. A matching title alone cannot establish that the file reached the exporter.

Run `docker compose down -v` to delete the sandbox and its test data.

## Documentation

[Documentation site](https://williamvdg.me/plex-test-harness/) · [Source guide](docs/index.md) · [Installation](docs/installation.md) · [Usage](docs/usage.md) · [Configuration](docs/configuration.md) · [Troubleshooting](docs/troubleshooting.md)

## Support

File an [issue](https://github.com/willtheorangeguy/plex-test-harness/issues/new/choose) with your server version and sanitized failure details.

## Contributing

Contributions welcome. See the org-wide [Contributing Guide](https://github.com/willtheorangeguy/.github/blob/main/CONTRIBUTING.md) and [Code of Conduct](https://github.com/willtheorangeguy/.github/blob/main/CODE_OF_CONDUCT.md).

## License

MIT — see [`LICENSE.md`](LICENSE.md). Upstream software retains its own terms.

## Credits

[Plex](https://github.com/plexinc/pms-docker) supplies the server interface. FFmpeg generates the fixtures. See [upstream.json](upstream.json) for the exact versions.
