# Troubleshooting

Start with `reports/<suffix>/result.json` in a source checkout. Check the phase and look for the first error in the terminal. The saved log contains allowlisted event keywords only.

## Capture a failure

```powershell
$env:KEEP_ON_FAILURE = "1"
python harness.py test
```

For a printed name such as `plexharnesst0123456789`, select the suffix only. Review the output before resetting that project.

```powershell
$env:HARNESS_PROJECT = "t0123456789"
python harness.py logs
python harness.py reset
Remove-Item Env:HARNESS_PROJECT,Env:KEEP_ON_FAILURE
```

## The server starts but setup fails

An HTTP 400 during library creation can indicate a scanner mismatch. Restore the pinned PMS image and the Plex Movie scanner with the tv.plex.agents.movie agent.

## Media is missing

Compare the generated paths against [the manifest](architecture.md). Run `python harness.py seed` against a running source sandbox to request another scan. In a release directory inspect `docker compose logs init seed` privately. A successful startup alone cannot confirm indexing.

## The extension check fails

An absent result is expected only before export. Confirm that the integration exits successfully and writes the expected JSON to /client/result.json. Restore the reference settings in a fresh shell to isolate failures in custom code.

## The UI port is occupied

Set `UI_PORT` before starting the stack. If another checkout uses the same Docker engine, review [project isolation](roadmap.md) first.
