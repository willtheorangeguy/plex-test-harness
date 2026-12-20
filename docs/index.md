# Plex Test Harness

Check a movie inventory exporter against an unclaimed Plex Media Server. Use the packaged check to inspect a working example or run the source suite before changing your own integration.

## Key features

- Export both rating keys and file names without claiming PMS.
- Generate two H.264 movies with FFmpeg.
- Replace the exporter and its assertions from a source checkout.
- Run two disposable projects concurrently with `python harness.py verify`.

## Quick start

From a [prepared source checkout](installation.md), run the baseline.

```bash
python harness.py test
```

PMS issues a rating key for each clip. The exporter reads the first media part for each video and writes the basename under that key. A matching title alone cannot establish that the file reached the exporter.

## Where to next

<div class="wt-grid" markdown>

[:material-rocket-launch: **Getting started**<br>Run the published example](getting-started.md){ .wt-card }

[:material-tune: **Configuration**<br>Choose a port, build or project](configuration.md){ .wt-card }

[:material-code-tags: **Extension development**<br>Substitute your own code](development.md){ .wt-card }

[:material-test-tube: **Testing**<br>Interpret a failed control](testing.md){ .wt-card }

</div>

## Support

Check [troubleshooting](troubleshooting.md) before [opening an issue](https://github.com/willtheorangeguy/plex-test-harness/issues). Remove credentials and private URLs from evidence.
