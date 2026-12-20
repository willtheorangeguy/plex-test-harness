# Scope and limitations

## Compatibility

The pinned server identifies itself as Plex 1.43.6.11212-fa660d0cd. The reference interface is `PMS XML API`. The registry advertises Linux targets `amd64 arm64 arm/v7`. The recorded run used x86_64 and the release workflow builds for Linux amd64. Other targets have no recorded validation here.

## Project isolation

Interactive source checkouts of this repository share the default Compose project on the same Docker engine. Their local credentials can differ. Running reset from one checkout can remove the other's volumes. Use automatic test names for parallel tests and [explicit release project names](deployment.md) for side-by-side inspection.

## Coverage boundary

The inventory scenario covers unclaimed local PMS. Claimed enrollment has no recorded verification. Webhooks and legacy Plex plugins are outside the harness. Review [configuration](configuration.md) before testing another release.
