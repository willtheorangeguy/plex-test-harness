# Extension development

Start from a passing [source test](testing.md). Keep experimental code on a disposable server.

## Substitute your extension

Run this from the repository root in PowerShell.

```powershell
$env:COMPOSE_OVERRIDE = "compose.example.yaml"
$env:TEST_HOOK = "reference/check.py"
python harness.py test
```

Copy compose.example.yaml and override the integration service's image, entrypoint and command to run your own one-shot exporter. Compose resolves build contexts and relative mounts from this checkout. Keep the network settings, SERVER_URL and /client volume. Exit zero after writing /client/result.json. The example writes an extra marker to demonstrate replacement.

`TEST_HOOK` is a self-contained Python file copied into the isolated runner. Read SERVER_URL from the environment, /manifest.json for expected paths and /client/input.json for expected IDs and token (empty for unclaimed PMS, optional PLEX_TOKEN in the environment). Exit nonzero on a failed assertion. A custom hook owns its checks and replaces the built-in controls. Unset overrides to restore the baseline.

## Override the service

The included Compose example changes the integration command.

```yaml
services:
  integration:
    command: [alternate.py]
```

The alternate exporter writes a second marker. The sample hook checks that marker and the exported data. Keep `SERVER_URL` and the shared client volume when replacing the image.

## Return to the baseline

Open a clean shell without overrides and run `python harness.py test`. Review [CI/CD](ci-cd.md) before opening a pull request.
