# WinContainers runtime test: Nextcloud

- Template: `Nextcloud` (`nextcloud:latest` + `mariadb:11`)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows (this machine)
- Compose under test: the catalog entry with the bundled `db` service and healthcheck

## Procedure

1. Pulled `nextcloud:latest` and `mariadb:11`.
2. Created network `nc-test`, volumes `nc_test_data` and `nc_test_db`.
3. Started MariaDB as container `db` on `nc-test` with the template's environment
   (`MARIADB_DATABASE=nextcloud`, `MARIADB_USER=nextcloud`, ...).
4. Waited until `mariadb-admin ping` returned `mysqld is alive`.
5. Started `nextcloud:latest` as `nc-test-app` on `nc-test` with `8080:80`,
   `MYSQL_HOST=db`, and `nc_test_data:/var/www/html`.
6. Opened http://localhost:8080 in the browser: the installer page loaded
   (title `Nextcloud`, "Create administration account"), no console errors.
7. Completed the installer with the admin account and the MariaDB settings.
8. The installer finished and the app redirected to the authenticated
   "Recommended apps" / Dashboard pages - proving the database connection works.
9. Stopped and started `nc-test-app`; http://localhost:8080 returned HTTP 200
   and the Dashboard still rendered ("Dashboard - Nextcloud").

## Result

PASS - the bundled database service fixes the template, and data persists
across a container restart.

## Cleanup

Removed containers `nc-test-app` and `db`, volumes `nc_test_data` and
`nc_test_db`, and network `nc-test`. Pulled images were kept for reuse.
