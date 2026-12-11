# WinContainers runtime test: Grist

- Template: `Grist` (`gristlabs/grist:latest`)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2 (10.0.26340)
- Change under test: new catalog entry on host port `18271:8484`, with the
  `grist_data` volume mounted at `/persist`

## Image note

Issue #27 names `grist/grist:latest`. Docker Hub returns HTTP 404 for the
`grist/grist` repository. The upstream documentation names
`gristlabs/grist`, so the catalog uses `gristlabs/grist:latest`
(`sha256:1fd315b7d358f257fe55ace40698b68f305321eec0bb77b7252001482009ea44`).
The image exposes `8484/tcp`.

## Procedure

1. Confirmed the image repositories: `grist/grist` returned 404 from the
   Docker Hub API; `gristlabs/grist:latest` returned 200 and was pulled.
2. Created volume `grist_data` and started container `grist-test` with
   `18271:8484`, `grist_data:/persist`,
   `GRIST_SESSION_SECRET=change-me`, and
   `GRIST_DEFAULT_EMAIL=admin@example.com`.
3. `GET http://localhost:18271/` returned HTTP 200 with title
   `Welcome to Grist`.
4. Opened http://localhost:18271 in the in-app browser. The boot-key page
   rendered; the console had no errors.
5. Read the one-time `BOOT KEY` from the container logs, entered it on the boot
   page, and confirmed `admin@example.com` as the administrator. The boot page
   redirected to `/admin/setup`.
6. Completed the first-run server step (Community edition, auto-detected base
   URL confirmed), the sandbox step (Pyodide selected; gVisor was also
   reported ready), and the authentication step (no authentication, suitable
   only for this local test). Persistent storage was confirmed in the Backups
   step. The optional final Apply & restart step was not needed for the test;
   the container was restarted directly instead.
7. Opened `/welcome/home` and created a blank document named
   `Persistence Test`.
8. In `Table1`, entered `5` in A1 and `7` in B1, then entered the formula
   `=$A+$B` in C1. Grist changed C to a formula column and displayed `12`.
9. Stopped and started `grist-test`. Reopened
   `/o/docs/vr24bpD8e14q/Persistence-Test`: the title, the `5` and `7` values,
   and the `12` formula result were still present, and the column still showed
   the `$A+$B` formula.
10. Final in-app browser check: the document rendered with fields
    `5, 7, 12` and no console errors.

## Result

PASS - the page loads, first-run boot/admin setup works, the spreadsheet and
Python-style formula evaluation work, and the document plus formula result
persist across a container restart in `grist_data`.

## Observations and limitations

- Grist now prints a one-time boot key in the container logs. The template
  deliberately leaves it unset; users must open the logs to complete the first
  boot, or set `GRIST_BOOT_KEY` themselves (see the setup notes).
- `GRIST_SESSION_SECRET=change-me` and `GRIST_DEFAULT_EMAIL=admin@example.com`
  are demo values. No authentication provider is configured; the setup wizard
  can leave the server open for local use or add SSO.
- The optional Backups step defaults to `No external storage`; documents live
  in the local `grist_data` volume. Removing the volume deletes all documents.
- During the wizard's sandbox/apply request the browser saw two transient
  HTTP 500 console messages; the server recovered immediately and the final
  document check had no console errors. One aborted
  `GET /api/probes/sandbox-providers` request was recorded during a
  navigation, with no page error.
- The in-app browser screenshot tool requires a visible desktop window and
  returned that error in this session; page/console/DOM checks ran through the
  in-app browser, while screenshots were captured with Playwright.

## Cleanup

Removed container `grist-test` and volume `grist_data`. No custom network was
created. The pulled image was kept for reuse.

Final cleanup check: no `grist-test` container, `grist_data` volume, test
network, or browser tab remains.
