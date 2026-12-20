# Testing

Run the source suite from a clean shell to exercise setup, extension behavior and cleanup in one command.

```bash
python harness.py test
```

## What must pass

1. Build the fixture tools and start Plex with fresh volumes.
2. Discover the expected media twice. The second seed must return the same data.
3. Reject a missing output file before running the exporter. Then compare the new export with the live expected values.
4. Keep the assertion tied to the current server IDs. An export from a previous run cannot satisfy the missing-output check.

## Evidence

The launcher writes `reports/<suffix>/result.json` and `events.log` before cleanup. Look for `"passed": true` and a negative control of `missing integration output`. The repository's `validation.json` is a recorded example from Plex 1.43.6.11212-fa660d0cd.

## Concurrency

```bash
python harness.py verify
```

This starts two separate test projects. Each gets its own media, credentials and state. Both must exit successfully. A replacement hook owns its assertions and skips the default control. See [troubleshooting](troubleshooting.md) to keep a failed run.
