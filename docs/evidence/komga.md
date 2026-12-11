# WinContainers runtime test: Komga

- Template: `Komga` (`gotson/komga:latest`, v1.30.3-master)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2 (10.0.26340)
- Access under test: http://localhost:18311
- Compose under test: the catalog entry (`18311:25600`,
  `komga_config:/config`, `komga_library:/data`)

## Procedure

1. Pulled `gotson/komga:latest`
   (`sha256:3585021bc37f2a6dd4247c7501c918cf5d760f4e20aaded6cbdc02730369e115`).
2. Created network `apps-media-net` and volumes `komga_config` and
   `komga_library`.
3. Started `komga-test` on `apps-media-net` with `18311:25600`,
   `komga_config:/config`, and `komga_library:/data`.
4. The container log reported `Tomcat started on port 25600` and
   `Started ApplicationKt`; the first-run search index was built.
5. Opened http://localhost:18311 in a real Chrome run (headless Chrome through
   Playwright; the in-app browser connection was unavailable in this session).
   The SPA loaded, redirected to `/login?redirect=%2Fdashboard`, and displayed
   "This Komga server is not yet active, you need to create a user account to
   be able to access it."
6. Clicked `CREATE USER ACCOUNT` and created the first account with a test
   email and password. The browser navigated to
   `http://localhost:18311/welcome`, rendered the authenticated navigation
   (Home, Libraries, Import, Media, History, Server, My Account, Log Out), the
   message "Welcome to Komga", "No libraries have been added yet!", and the
   `ADD LIBRARY` action. The footer reported `v1.30.3-master`.
7. Console check: the only error was a 401 response from
   `/api/v2/users/me`, which is the expected unauthenticated session probe on
   the login page. There were no uncaught JavaScript errors.
8. Stopped and started `komga-test`. http://localhost:18311 returned the plain
   sign-in form (no create-account prompt), and the account created before the
   restart signed in successfully and returned to `/welcome` with the same
   empty-library state, confirming that the account persisted in
   `komga_config`.

## Result

PASS - the login page loads, the first account can be created, the
authenticated welcome page renders, and the account survives a container
restart. The `komga_library` volume was created and mounted empty as expected;
no comics were imported in this test.

## Cleanup

Removed container `komga-test`, volumes `komga_config` and `komga_library`, and
network `apps-media-net`. Browser processes and temporary screenshots were
removed after the run. The pulled image was kept for reuse.
