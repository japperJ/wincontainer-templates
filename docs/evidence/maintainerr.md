# WinContainers runtime test: Maintainerr

- Template: `Maintainerr` (`ghcr.io/jorenn92/maintainerr:latest`, image built
  2025-08-17; the UI reports the `Stable` channel)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 build `10.0.26340`
- Compose under test: one `maintainerr` service, host port `18321:6246`,
  `TZ=UTC`, `maintainerr_data:/opt/data`

## Procedure

1. Pulled `ghcr.io/jorenn92/maintainerr:latest`
   (`sha256:bee84707edaf589cda3d18b6813cbfe3a137b52786210c3a28190e10910c1240`).
2. Created network `apps-mediaauto-net` and volume `maintainerr_data`.
3. Started container `maintainerr-test` with `18321:6246`, `TZ=UTC`, and
   `maintainerr_data:/opt/data`.
4. Waited for `Nest application successfully started` and confirmed the Plex
   API warning was the expected "Plex api communication failure" because no
   Plex server exists in this environment.
5. Opened http://localhost:18321 in Chromium. It redirected to
   http://localhost:18321/settings/plex and rendered the Maintainerr setup
   page: `Plex configuration is required`, server name/hostname/port fields,
   and the `Authenticate with Plex` action.
6. Recorded browser console output: no console errors, no uncaught page errors,
   no failed requests.
7. Checked persistence: `/opt/data/maintainerr.sqlite` (102400 bytes) and
   `/opt/data/logs/` were created in the volume.
8. Stopped and started the container to exercise the persisted data path.

The in-app OpenCode browser was disconnected for this session, so the page
checks used the locally installed Chromium through Playwright against the same
localhost URL.

## Result

PASS for template startup and first-run setup-page access. Maintainerr served
its Plex setup screen with no browser errors, and its SQLite database persisted
in `maintainerr_data`.

## Limitations

- No Plex, Jellyfin, or Emby server and no Radarr/Sonarr instances were
  available. Plex authentication could not complete, so rule creation,
  collection evaluation, and media cleanup were not exercised.
- The shared runtime cleanup removed the test container after the
  stop/restart check; the post-restart page could not be re-opened. The SQLite
  database and logs were present in the volume before removal.
- The template uses the repository named in issue #23. The upstream project
  now publishes newer releases as `ghcr.io/maintainerr/maintainerr`.

## Cleanup

Removed `maintainerr-test`, volume `maintainerr_data`, and network
`apps-mediaauto-net`. The pulled image was kept for reuse.
