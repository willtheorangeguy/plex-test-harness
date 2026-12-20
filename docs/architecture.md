# Architecture

## Overview

The launcher generates fixtures before scanning. It resolves live IDs from Plex so a clean database can assign new keys on every run.

```mermaid
flowchart LR
    F[FFmpeg] --> V[(Media volume)]
    V -->|read only| S[Plex]
    B[Bootstrap] -->|scan| S
    S -->|indexed IDs| C[Client state]
    P[Exporter] -->|read| S
    P -->|JSON file| T[Assertion]
    C --> T
```

## Components

### Fixture generator

The pinned FFmpeg 9.0.2-1 image supplies the tools. The generator writes synthetic media and checks it with ffprobe. The manifest names these files.

- `Movies/Amber Orbit (2021)/Amber Orbit (2021).mp4`
- `Movies/Silver Vale (2022)/Silver Vale (2022).mp4`

### Server and bootstrap

The server mounts media read-only. Bootstrap checks readiness, provisions missing state and polls for the fixtures. No Plex account or Plex Pass is needed. The exporter and test client share the PMS network namespace, so loopback reaches the unclaimed server.

### Reference extension

PMS issues a rating key for each clip. The exporter reads the first media part for each video and writes the basename under that key. A matching title alone cannot establish that the file reached the exporter.

## Data flow

The source launcher builds before starting the server. Bootstrap writes the expected data and test credential under `/client`. The [reference check](api.md) uses the internal URL `http://127.0.0.1:32400`. Compose shares the server network namespace with both clients so they can reach unclaimed PMS. The development UI uses a separate relay bound to loopback.

## Directory layout

```text
bootstrap/      Readiness, setup and discovery
fixtures/       Manifest, generator and image definition
reference/      Exporter and replacement example
release/        Standalone image and Compose template
runtime/        Ignored per-project state
reports/        Local test evidence
```

Compare [configuration](configuration.md) before changing an image or mount.
