# Local verification

Tested 2026-12-19 on Windows AMD64 with Docker Desktop Linux x86_64 and Compose 5.6.1. The registry advertises Linux amd64 arm64 arm/v7. Other architectures were not tested.

Server 1.43.6.11212-fa660d0cd. Interface: PMS XML API. See validation.json for the immutable image reference, discovered fixture IDs and result from a clean Git index export.

- Passed the baseline with mingw32-make test, including generation, ffprobe, real setup, repeated seeding, discovery and execution.
- Negative control passed with missing integration output.
- Two concurrent Compose projects passed and removed their disposable volumes.
- Replacement path passed using the alternate exporter and custom hook. No third-party plugin was supplied.
- GitHub-hosted CI has not run.
