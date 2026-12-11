# WinContainers runtime test: Linkwarden

- Template: `Linkwarden` (`ghcr.io/linkwarden/linkwarden:latest` +
  `postgres:16-alpine`)
- Tested: 2026-12-11
- WinContainers: container runtime driven through the Wincontainer MCP server;
  page checks in local headless Chrome (in-app browser disconnected)
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2 (10.0.26340.10147)
- Compose under test: the catalog entry with the bundled `db` service and
  `pg_isready` healthcheck
- Host port: `18241` -> container `3000/tcp`, http://localhost:18241

## Procedure

1. Pulled `ghcr.io/linkwarden/linkwarden:latest` (v2.17.0) and
   `postgres:16-alpine`.
2. Created network `reading-net` and volumes `linkwarden_test_data` and
   `linkwarden_test_db`.
3. Started PostgreSQL as container `linkwarden-test-db` with
   `POSTGRES_USER=linkwarden`, `POSTGRES_PASSWORD=linkwarden`,
   `POSTGRES_DB=linkwarden`, and
   `linkwarden_test_db:/var/lib/postgresql/data`.
4. Waited until `pg_isready -U linkwarden` reported
   `/run/postgresql:5432 - accepting connections`.
5. Started the Linkwarden image as `linkwarden-test` on `reading-net` with
   `18241:3000`, `linkwarden_test_data:/data`, and the template environment
   (`NEXTAUTH_URL=http://localhost:18241`, `NEXTAUTH_SECRET=change-me`,
   `DATABASE_URL`). The test `DATABASE_URL` used the test container name
   `linkwarden-test-db`; the catalog Compose entry uses the service name `db`.
6. The logs showed all Prisma migrations applied and Next.js ready. The login
   page returned HTTP 200.
7. Opened http://localhost:18241/ in a browser: the root route redirected to
   `/login` and rendered "Welcome back!" with Username/Password and a Sign Up
   link; no console errors.
8. Opened `/register`, created the disposable account
   `readtest` / `change-me-123` (display name "Reading Test"), then signed in.
   The app redirected to `/dashboard` and showed the account menu.
9. Added a bookmark through the "New Link" dialog for
   `https://miniflux.app/`. The dashboard then showed Link count 1, Collection
   count 1 (Unorganized), and a card with the archived preview titled
   "Miniflux - Minimalist and Opinionated Feed Reader".
10. Stopped the app and PostgreSQL containers, started them again, and waited
    for the migrations and Next.js server. Signed in again as `readtest`; the
    dashboard still showed the same link and archived preview, and the archive
    files were present under `/data/data/archives`.

## Result

PASS - the login and registration pages load, account creation and sign-in
work, a bookmark can be created, and the account, link, and archived preview
persist across a full stack restart.

## Limitations

- The in-app browser for this subagent session reported `browser.disconnected`,
  so page verification used a local headless Chrome via Playwright against the
  same localhost URLs (DOM snapshots, console-error capture, and screenshots).
- The runtime test used a shared test network, so the database hostname was the
  container name instead of the Compose service alias `db`.
- This minimal template intentionally omits Meilisearch. Login, bookmarking,
  and archiving work, but full-text search was not tested. Add a
  `getmeili/meilisearch` service plus `MEILI_HOST`/`MEILI_MASTER_KEY` if search
  is required.
- `NEXTAUTH_SECRET=change-me` and the database password are insecure demo
  defaults and must be replaced before exposing the instance.

## Cleanup

Removed containers `linkwarden-test` and `linkwarden-test-db`, volumes
`linkwarden_test_data` and `linkwarden_test_db`, and network `reading-net`.
Pulled images were kept for reuse.
