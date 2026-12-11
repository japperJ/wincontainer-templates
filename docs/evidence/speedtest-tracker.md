# WinContainers runtime test: Speedtest Tracker

- Template: `Speedtest Tracker` (`lscr.io/linuxserver/speedtest-tracker:latest`, app v1.15.3, LinuxServer v1.15.3-ls186)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2 (10.0.26340)
- Access under test: http://localhost:8088

## Procedure

1. Pulled `lscr.io/linuxserver/speedtest-tracker:latest`.
2. Generated a valid Laravel application key with
   `python -c "import base64,os; print('base64:'+base64.b64encode(os.urandom(32)).decode())"`.
3. Created network `apps-dash-net` and volume `speedtest_test_config`.
4. The first start used the issue's proposed `8088:8080` mapping, but the
   image's nginx listens on container port 80. Requests were reset
   (`ERR_CONNECTION_ABORTED`) and the container logs showed nginx listening on
   80 and 443. Recreated the container with `8088:80` and
   `APP_URL=http://localhost:8088`.
5. Opened http://localhost:8088. The app returned HTTP 200, redirected to
   `/getting-started`, and rendered the "Getting Started - Speedtest Tracker"
   page with no console errors.
6. Signed in with the documented first-run account
   `admin@example.com` / `password`. The admin dashboard loaded at `/admin`
   and showed version v1.15.3.
7. Changed the profile name from `Admin` to `WinContainers Admin` and saved it.
   Stopped and started `speedtest-test`, signed in again, and confirmed the
   profile still showed `WinContainers Admin`, proving the SQLite database in
   `speedtest_config` persists. No console errors after the restart.
8. The template keeps the documented `APP_KEY=base64:replace-me` placeholder
   and documents that a real key must be generated before first start. The
   runtime test used a generated key.

## Result

PASS with a corrected port mapping - the image serves HTTP on container port
80, not 8080, so the template maps `8088:80`. The UI, default admin login, and
profile persistence work across a restart.

## Cleanup

Removed container `speedtest-test`, volume `speedtest_test_config`, and
network `apps-dash-net`. Browser process and temporary screenshots were
removed after the run. The pulled image was kept for reuse.
