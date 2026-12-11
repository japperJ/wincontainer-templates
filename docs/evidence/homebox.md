# WinContainers runtime test: HomeBox

- Template: `HomeBox` (`ghcr.io/sysadminsmedia/homebox:latest`)
- Image digest: `ghcr.io/sysadminsmedia/homebox@sha256:9d0b64776c694f018c0ca06faf52105a33ca376024f46bb58e6ab0e2b728bb61`
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows (this machine)
- Compose under test: the catalog entry with `7745:7745`,
  `HBOX_OPTIONS_ALLOW_REGISTRATION=true`, and `homebox_data:/data`

## Procedure

1. Pulled `ghcr.io/sysadminsmedia/homebox:latest` (HomeBox v0.27.1, commit
   `1fd2882`).
2. Created network `apps-finance-net` and volume `homebox_data`.
3. Started the image as `homebox-test` with only
   `HBOX_OPTIONS_ALLOW_REGISTRATION=true`. The container exited immediately
   with status 2 because HomeBox 0.26 and later require
   `HBOX_AUTH_API_KEY_PEPPER`.
4. Re-created `homebox-test` with a disposable demo
   `HBOX_AUTH_API_KEY_PEPPER` (32+ characters). The container started and
   reported healthy.
5. Checked `GET /api/v1/status`: HTTP 200,
   `{"health":true,"build":{"version":"v0.27.1",...},"allowRegistration":true}`.
6. Opened http://localhost:7745 in Chromium. The login page rendered with
   Email, Password, Login, and Register controls. The Register button confirms
   that registration is enabled.
7. Collected the browser console on the fresh profile. There was one
   application console error:
   `Failed to set theme TypeError: Cannot read properties of null (reading
   'theme')` from `/set-theme.js`. The script assumes a
   `homebox/preferences/location` localStorage entry exists; a brand-new
   browser profile has none. The login page still rendered and no page errors
   were reported.
8. Clicked Register and confirmed the registration form rendered with Email,
   Name, and Password fields plus the Register button.
9. Filled the form with disposable values. Before the account-creation step
   completed, the test environment restarted and the automation session was
   interrupted. Account creation, login, and restart persistence were not
   verified.

## Result

FAILED - the container starts and serves the first-run login and registration
pages only after the mandatory API-key pepper is configured, but the required
account-creation and restart/persistence checks did not complete. The template
is recorded as failed in `templates.tests.yaml` until a full retest passes.

## Cleanup

Removed containers `actual-test` and `homebox-test`, volumes `actual_data` and
`homebox_data`, and network `apps-finance-net`. Pulled images were kept for
reuse.

## Limitations

- The account creation and persistence check was interrupted by an environment
  restart, so this is an incomplete acceptance test rather than a product
  failure.
- The in-app browser was not connected in this subagent session, so the pages
  were inspected with a provider-owned headless Chromium 158 instance.
- The disposable account credentials were not recorded.
- The `Failed to set theme` console error is upstream behavior in v0.27.1 on a
  fresh browser profile and is non-fatal; it is documented in the template
  setup notes.
