# WinContainers runtime test: PhotoPrism

- Template: `PhotoPrism` (`photoprism/photoprism:latest` + `mariadb:11`)
- Tested: 2026-12-11
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2 (10.0.26340)
- Change under test: database server corrected from `db:4001` to `db:3306`

## Procedure

1. Pulled `photoprism/photoprism:latest` and `mariadb:11`.
2. Created network `pp-test`, volumes `pp_test_storage`, `pp_test_originals`, `pp_test_db`.
3. Started MariaDB as `pp-db` with database `photoprism` and confirmed
   `mariadb-admin ping` returned `mysqld is alive`.
4. Started PhotoPrism as `pp-app` with `2342:2342`, the template environment,
   and `PHOTOPRISM_DATABASE_SERVER=pp-db:3306`.
5. Opened http://localhost:2342 in the browser: the PhotoPrism login page
   rendered (screenshot captured), no console errors.
6. Signed in with the template demo account `admin` / `admin`. The app
   redirected to `/library/browse` and showed "No pictures found", proving the
   MariaDB connection and user lookup work.
7. Stopped and started `pp-app`; `/library/browse` loaded again with HTTP 200.

## Result

PASS - the database connection fix works and the app survives a restart.

## Cleanup

Removed containers `pp-app` and `pp-db`, volumes `pp_test_storage`,
`pp_test_originals`, `pp_test_db`, and network `pp-test`.
