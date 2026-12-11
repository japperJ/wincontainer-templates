# WinContainers runtime test: Actual Budget

- Template: `Actual Budget` (`actualbudget/actual-server:latest`)
- Image digest: `actualbudget/actual-server@sha256:8d54b6672b0f006b24280899baa16feb84f68b4e79b14040aaaed4227ebe3316`
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows (this machine)
- Compose under test: the catalog entry with `5006:5006` and `actual_data:/data`

## Procedure

1. Pulled `actualbudget/actual-server:latest` (image built 2026-12-01, Actual
   Server v26.12.0).
2. Created network `apps-finance-net` and volume `actual_data`.
3. Started the image as `actual-test` on `apps-finance-net` with
   `5006:5006` and `actual_data:/data`.
4. Opened http://localhost:5006 in Chromium. The server redirected to
   `/bootstrap` and rendered "Welcome to Actual!" with Password and Confirm
   password fields. No page errors and no console errors.
5. Set a disposable server password. `GET /account/needs-bootstrap` then
   returned `{"bootstrapped":true,"loginMethod":"password"}`.
6. Opened `/login` and confirmed the "Sign in to this Actual instance" page.
   Signed in with the disposable password.
7. Clicked "Start budgeting", which created the budget file "My Finances" and
   opened `/budget`. The budget page rendered with accounts, months, and
   categories. No console errors or page errors.
8. Confirmed the server wrote persistence files under `/data`:
   `server-files/account.sqlite`, `user-files/group-*.sqlite` (16 KB), and a
   27 KB `user-files/file-*.blob`.
9. Stopped and started `actual-test`. `GET /health` returned
   `{"status":"UP"}`.
10. Signed in again. The Files page listed "My Finances" as still available for
    download, and opening it rendered the budget page again.

## Result

PASS - the first-run password bootstrap, login, budget creation, and budget
persistence across a container restart all work. No application console or
page errors were observed.

## Cleanup

Removed containers `actual-test` and `homebox-test`, volumes `actual_data` and
`homebox_data`, and network `apps-finance-net`. Pulled images were kept for
reuse.

## Limitations

- The in-app browser was not connected in this subagent session, so the pages
  were driven and inspected with a provider-owned headless Chromium 158
  instance. The console and accessibility results come from that browser.
- Playwright emitted warnings about persistent storage not being granted and
  service-worker registration being blocked. These are test-harness warnings,
  not application errors.
- The disposable server password was not recorded. No screenshots are
  committed; the accessibility snapshots and console output are summarized
  above.
