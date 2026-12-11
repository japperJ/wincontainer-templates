# WinContainers runtime test: Authentik

- Template: `Authentik` (`ghcr.io/goauthentik/server:2026.11.0` + `postgres:16-alpine` + `redis:alpine`)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2 (10.0.26340)
- Compose under test: the catalog entry with the bundled PostgreSQL and Redis services

## Procedure

1. Pulled `ghcr.io/goauthentik/server:2026.11.0`, `postgres:16-alpine`, and
   `redis:alpine`.
2. Created network `access-test-net` and volumes `authentik_test_db`,
   `authentik_test_redis`, `authentik_test_media`, `authentik_test_certs`.
3. Started `authentik-test-postgres` with the template's database settings and
   waited for `pg_isready` to report `accepting connections`.
4. Started `authentik-test-redis`; `redis-cli ping` returned `PONG`.
5. Started the worker as `authentik-test-worker` and the server as
   `authentik-test` with the template's `AUTHENTIK_*` environment (the test used
   the container names as hosts instead of the Compose service names).
6. The server waited for the database lock while the worker applied migrations;
   the first start took roughly 90 seconds. The server then logged
   `server notified us ready, marked ready for operation`.
7. Opened http://localhost:19000: it returned HTTP 200 and redirected to
   `/if/flow/initial-setup/`. The page title was `Welcome to authentik!` and it
   asked for an admin email, password, password confirmation, and base URL.
8. Completed the initial setup with a demo email (`admin@example.com`), a
   throwaway password, and base URL `http://localhost:19000`. The flow created
   `akadmin` and redirected to `/if/user/library` (`Applications - authentik`).
9. Opened https://localhost:19443 with certificate verification ignored: the
   same authentik flow loaded over the self-signed HTTPS listener.
10. Stopped the server, worker, Redis, and PostgreSQL, then started PostgreSQL
    and Redis followed by the worker and server.
11. Reopened http://localhost:19000: it redirected to the default
    authentication flow and rendered the login form. Signed in as `akadmin`
    with the password created in step 8; the Applications page loaded again,
    proving the account and configuration survived the restart.
12. Recreated the server and worker one final time with the exact template
    environment, including `AUTHENTIK_STORAGE__MEDIA__FILE__PATH=/media`.
    Both started against the existing database, and the login flow accepted
    `akadmin` again.

## Result

PASS - the full stack starts, the setup and login pages render over HTTP and
HTTPS, first-run admin creation succeeds, and the account persists across a
restart of all four containers.

## Cleanup

Removed containers `authentik-test`, `authentik-test-worker`,
`authentik-test-postgres`, and `authentik-test-redis`; volumes
`authentik_test_db`, `authentik_test_redis`, `authentik_test_media`, and
`authentik_test_certs`; and network `access-test-net`. Pulled images were kept
for reuse.

## Limitations

- The desktop browser bridge was disconnected in this subagent session, so the
  pages were loaded and screenshotted with Playwright-controlled Microsoft Edge
  against the same localhost URLs. Page titles, form fields, buttons, and
  browser console errors were captured.
- The HTTPS listener uses an authentik self-signed certificate, so the browser
  warned until certificate verification was ignored.
- The worker runs without `/var/run/docker.sock`; automatic outpost deployment
  is therefore not exercised.
