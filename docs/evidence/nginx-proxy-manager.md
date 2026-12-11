# WinContainers runtime test: Nginx Proxy Manager

- Template: `Nginx Proxy Manager` (`jc21/nginx-proxy-manager:latest`, v2.17.1)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2 (10.0.26340)
- Compose under test: the catalog entry with `18180:80`, `18181:81`,
  `18443:443`, `npm_data:/data`, and `npm_letsencrypt:/etc/letsencrypt`

## Procedure

1. Pulled `jc21/nginx-proxy-manager:latest`.
2. Created network `access-test-net` and volumes `npm_test_data` and
   `npm_test_letsencrypt`.
3. Started `npm-test` with the template's three port mappings and both volumes.
4. Opened http://localhost:18181: the page loaded with title
   `Nginx Proxy Manager` and showed a first-run form asking for a full name,
   email address, and new password. It did **not** show a login form on the
   fresh volume.
5. Created the first administrator with the upstream-documented demo values
   `admin@example.com` / `changeme`. The dashboard loaded and reported
   `0 Proxy Hosts`, `0 Redirection Hosts`, `0 Streams`, `0 404 Hosts`, and
   version `v2.17.1`.
6. Opened http://localhost:18180: it returned HTTP 200 and served the default
   site (`Congratulations! You've successfully started the Nginx Proxy
   Manager.`).
7. Checked https://localhost:18443 before creating any proxy host or
   certificate: Nginx rejected the TLS handshake for `localhost`
   (`ERR_SSL_UNRECOGNIZED_NAME_ALERT`), which is expected for an empty NPM
   instance. There is no default certificate to serve.
8. Stopped and started `npm-test`.
9. Reopened http://localhost:18181: the login form rendered. Signed in as
   `admin@example.com` / `changeme`; the dashboard loaded again, proving the
   account persisted in `npm_data`.

## Result

PASS for the documented admin UI and HTTP listener: the first-run setup
completes, the login page loads after a restart, and the administrator persists.
HTTPS 18443 is correctly mapped but has nothing to serve until a proxy host with
a certificate is configured; this is documented in the template notes.

## Cleanup

Removed container `npm-test`, volumes `npm_test_data` and
`npm_test_letsencrypt`, and network `access-test-net`. The pulled image was kept
for reuse.

## Limitations

- The desktop browser bridge was disconnected in this subagent session, so the
  pages were loaded and screenshotted with Playwright-controlled Microsoft Edge
  against the same localhost URLs. Page titles, form fields, buttons, and
  browser console errors were captured.
- The metadata generator renders any mapping to container port 443 as an
  `http://` URL. For NPM, `http://localhost:18443` answers with HTTP 400
  (`The plain HTTP request was sent to HTTPS port`); the real endpoint is
  `https://localhost:18443` once a certificate exists.
- A proxy host was not created, so end-to-end proxying and Let's Encrypt
  issuance were not exercised.
