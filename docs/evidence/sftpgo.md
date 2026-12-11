# WinContainers runtime test: SFTPGo

- Template: `SFTPGo` (`drakkan/sftpgo:latest`, v2.8.0)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows `10.0.26340` (Windows 11 26H2)
- Test container: `sftpgo-test` on 18250:8080 and 2022:2022
- Volumes: `sftpgo_data:/srv/sftpgo`, `sftpgo_home:/var/lib/sftpgo`
- Environment: `SFTPGO_HTTPD__BINDINGS__0__PORT=8080`

## Procedure

1. Pulled `drakkan/sftpgo:latest` (digest
   `sha256:0696fa76dce518256ab2defbe64be3a2cc8ec3c64e419069ba35a877cc3f236a`).
2. Created network `apps-files-net`, then volumes `sftpgo_data` and `sftpgo_home`.
3. Started `sftpgo-test` with the catalog ports, environment, and volume mounts.
   The container reported `running`.
4. Requested http://localhost:18250: the server returned `302` to
   `/web/admin/setup`, and the setup page returned `200` with a form asking for
   `username`, `password`, and `confirm_password`. There is **no installation
   code and no default admin account** in this image; the first administrator
   is created in that form.
5. Browser access: the OpenCode browser MCP returned `browser.disconnected` for
   `tabs.open` and `tabs.list`, so no tab, snapshot, screenshot, or console log
   could be captured. The container access log does show a Chromium/Edge client
   (`Edg/159`) loading the setup page and all of its CSS/JS/font assets with
   `200`, which confirms the page renders in a browser, but this is not a
   substitute for the required browser evidence.
6. Completed the first-run setup over HTTP: `POST /web/admin/setup` with a
   **test-only** administrator `admin` and a temporary password. The POST
   returned `302`; a subsequent login `POST /web/admin/login` returned `200`
   and `/web/admin` returned the authenticated admin shell (29,942 bytes).
   This password is not part of the template and must not be reused.
7. Confirmed the SFTP port with `Test-NetConnection localhost -Port 2022`:
   `TcpTestSucceeded=True`.
8. No restart/persistence pass was completed. The stack was removed at the end
   of the session as requested, so the admin account and volume data were not
   checked across a restart.

## Result

**BLOCKED / not passed start-to-finish.** First-run setup, admin login, web
asset loading, and SFTP port reachability succeeded. The template is recorded
as `failed` in `templates.tests.yaml` because browser screenshot/snapshot
evidence and restart persistence are missing.

## Known limitations

- The template exposes the admin UI and API over plain HTTP; put TLS in front
  of it before any non-local use.
- The demo administrator is created interactively on first run. For automated
  deployments, upstream supports `SFTPGO_DEFAULT_ADMIN_USERNAME` and
  `SFTPGO_DEFAULT_ADMIN_PASSWORD` with default-admin creation enabled, but the
  template deliberately leaves the first-run setup in the UI.

## Cleanup

Removed `sftpgo-test`, volumes `sftpgo_data` and `sftpgo_home`, and network
`apps-files-net`. Pulled images were kept for reuse.
