# WinContainers runtime test: Miniflux

- Template: `Miniflux` (`miniflux/miniflux:latest` + `postgres:16-alpine`)
- Tested: 2026-12-11
- WinContainers: container runtime driven through the Wincontainer MCP server;
  page checks in local headless Chrome (in-app browser disconnected)
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2 (10.0.26340.10147)
- Compose under test: the catalog entry with the bundled `db` service and
  `pg_isready` healthcheck
- Host port: `18240` -> container `8080/tcp`, http://localhost:18240

## Procedure

1. Pulled `miniflux/miniflux:latest` and `postgres:16-alpine`.
2. Created network `reading-net` and volume `miniflux_test_db`.
3. Started PostgreSQL as container `miniflux-test-db` with
   `POSTGRES_USER=miniflux`, `POSTGRES_PASSWORD=miniflux`,
   `POSTGRES_DB=miniflux`, and `miniflux_test_db:/var/lib/postgresql/data`.
4. Waited until `pg_isready -U miniflux` reported
   `/run/postgresql:5432 - accepting connections`.
5. Started `miniflux/miniflux:latest` as `miniflux-test` on
   `reading-net` with `18240:8080` and the template environment
   (`DATABASE_URL`, `RUN_MIGRATIONS=1`, `CREATE_ADMIN=1`,
   `ADMIN_USERNAME=admin`, `ADMIN_PASSWORD=change-me`). The test
   `DATABASE_URL` used the test container name `miniflux-test-db`; the catalog
   Compose entry uses the service name `db` on its own project network.
6. `GET http://localhost:18240/` returned HTTP 200. In a browser the page
   loaded with title `Sign In - Miniflux`, the Username/Password form, and no
   console errors.
7. Signed in with `admin` / `change-me`; the app redirected to
   `/unread` with title `Unread - Miniflux`, proving the account created by
   `CREATE_ADMIN` and the database connection work.
8. Subscribed to `https://miniflux.app/feed.xml` with
   `POST /v1/feeds` (HTTP 201, `{"feed_id":1}`). The web UI then showed
   `Feeds (1)` with the Miniflux feed and 111 unread entries.
9. Stopped the app and PostgreSQL containers, started them again, and waited
   for both services. `pg_isready` passed, and after logging in the Feeds page
   still showed the same feed and 111 entries.

## Result

PASS - the login page loads, the documented admin credentials work, feed
subscription succeeds, and feeds/entries persist across a full stack restart.

## Limitations

- The in-app browser for this subagent session reported `browser.disconnected`,
  so page verification used a local headless Chrome via Playwright against the
  same localhost URLs (DOM snapshots, console-error capture, and screenshots).
- The runtime test used a shared test network, so the database hostname was the
  container name instead of the Compose service alias `db`.
- `ADMIN_PASSWORD=change-me` is an insecure demo default and must be changed
  before exposing the instance.

## Cleanup

Removed containers `miniflux-test` and `miniflux-test-db`, volume
`miniflux_test_db`, and network `reading-net`. Pulled images were kept for
reuse.
