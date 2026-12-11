# WinContainers runtime test: Tunarr

- Template: `Tunarr` (`ghcr.io/chrisbenincasa/tunarr:latest`, image version `2026.11.3`)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 build `10.0.26340`
- Compose under test: one `tunarr` service, host port `18320:8000`, `TZ=UTC`,
  `tunarr_data:/config`

## Procedure

1. Pulled `ghcr.io/chrisbenincasa/tunarr:latest`
   (`sha256:2652fda0d1058975e586916c32943562dd846cc13416fec727ac7aee181825d9`).
2. Created network `apps-mediaauto-net` and volume `tunarr_data`.
3. Started container `tunarr-test` with `18320:8000`, `TZ=UTC`, and
   `tunarr_data:/config`.
4. Waited for the log line `Tunarr is ready!` and the HTTP listener on port 8000.
5. Opened http://localhost:18320 in Chromium. It redirected to
   http://localhost:18320/web/welcome and rendered the Tunarr welcome/setup page
   (`Connect a media source`, `Scan your libraries`, `Create a channel`,
   `Watch from a client`, M3U and XMLTV links).
6. Recorded browser console output: no console errors, no uncaught page errors,
   no failed requests.
7. Checked the persisted data in the volume: `/config/tunarr/db.db`,
   `settings.json`, `xmltv.xml`, `data.ms/`, `backups/`, `cache/`, and `logs/`
   were created by the first run.
8. Stopped and started the container while checking that the volume kept the
   database and settings.

The in-app OpenCode browser was disconnected for this session, so the page
checks used the locally installed Chromium through Playwright. That browser
loaded the same http://localhost:18320 URL and captured the console/page/network
results above.

## Result

PASS for template startup and first-run page access. Tunarr served its setup
wizard with no browser errors, and the data directory persisted in
`tunarr_data`.

## Limitations

- No Plex, Jellyfin, Emby, or local media source was available, and no HDHomeRun
  tuner or IPTV client was connected. A channel could not be created, scanned,
  scheduled, or played, so the IPTV/playback path is not verified.
- The shared runtime cleanup removed the test container after the
  stop/restart check; the post-restart page could not be re-opened. The database
  and settings were present in the volume before removal.
- Tunarr stores its data under `/config/tunarr`; the template mounts the whole
  `/config` directory, which is what the test used.

## Cleanup

Removed `tunarr-test`, volume `tunarr_data`, and network
`apps-mediaauto-net`. The pulled image was kept for reuse.
