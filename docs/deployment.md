# Deployment

Use a separate directory for each downloaded Compose file. The published harness includes the fixture tools and exporter. The official server runs from its own digest.

## Inspect the stack

```bash
docker compose ps -a
docker compose logs seed
```

The `init` and `seed` jobs finish after setup. The server and UI relay stay running. The check service runs on demand as shown in [Getting started](getting-started.md). The UI listens at `http://127.0.0.1:32400/web`. The internal client uses `http://127.0.0.1:32400`.

Keep PMS unclaimed for release checks. Do not expose it on a LAN.

## Separate two release stacks

Assign unique project names and loopback ports. Use the same project option for every command on that stack.

```bash
UI_PORT=18091 docker compose -p plexone up -d
UI_PORT=18092 docker compose -p plextwo up -d
```

## Cleanup

```bash
docker compose -p plexone down -v
docker compose -p plextwo down -v
```

Omit `-v` to preserve state. For the default release project, run `docker compose down -v`. For a source checkout use the [launcher commands](usage.md) so the correct project and local state are selected.
