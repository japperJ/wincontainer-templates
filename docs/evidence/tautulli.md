# WinContainers runtime test: Tautulli

- Template: `Tautulli` (`lscr.io/linuxserver/tautulli:latest`, v2.19.2-ls256)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2 (10.0.26340)
- Access under test: http://localhost:18310
- Compose under test: the catalog entry (`18310:8181`, `PUID=1000`, `PGID=1000`,
  `TZ=UTC`, `tautulli_config:/config`)

## Procedure

1. Pulled `lscr.io/linuxserver/tautulli:latest`
   (`sha256:6f2fff64e6c5f826893d705c0e68099dd0afa3ece9d60f20e1d39ac26beecff6`).
2. Created network `apps-media-net` and volume `tautulli_config`.
3. Started `tautulli-test` on `apps-media-net` with `18310:8181`,
   `tautulli_config:/config`, and the template environment.
4. The container log reported `Tautulli is ready!` and the web server on
   `http://0.0.0.0:8181/`.
5. Opened http://localhost:18310 in a real Chrome run (headless Chrome through
   Playwright; the in-app browser connection was unavailable in this session).
   The page returned HTTP 200 with title `Tautulli - Login` and the text
   "On a new install, the username and password are in the Tautulli logs."
6. The container log printed the one-time setup credentials:
   `Setup wizard login` / `Username: tautulli` / generated password. Signed in
   with those credentials and the browser navigated to
   `http://localhost:18310/welcome`, title `Tautulli - Welcome |`.
7. The setup wizard rendered its full navigation (Welcome, Authentication,
   Plex Account, Plex Media Server, Activity Logging, Notifications, Database
   Import) and the Welcome step. No console errors were recorded; only two
   verbose DOM notices about missing autocomplete attributes.
8. Stopped and started `tautulli-test`. The login page returned at
   http://localhost:18310, the same generated credentials still worked, and the
   wizard reopened at `http://localhost:18310/welcome`, confirming that the
   account and wizard state persisted in `tautulli_config`.

## Result

PASS for startup, first-run access, and persistence. The login page and setup
wizard load and the generated setup account survives a restart.

Limitation: no Plex Media Server was available in this environment. Tautulli
needs a Plex server URL and token (entered through the wizard) before it can
show libraries, users, or playback statistics. This test did not complete the
Plex connection and does **not** claim that monitoring or statistics work.

## Cleanup

Removed container `tautulli-test`, volume `tautulli_config`, and network
`apps-media-net`. Browser processes and temporary screenshots were removed
after the run. The pulled image was kept for reuse.
