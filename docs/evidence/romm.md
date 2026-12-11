# WinContainers runtime test: RomM

- Template: `RomM` (`rommapp/romm:latest` + `mariadb:11` + `redis:7-alpine`)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows (this machine)
- Compose under test: the catalog entry with the bundled `db` and `redis` services, host port `18300:8080`
- Test containers: `romm-test`, `romm-db`, `romm-redis` on network `romm-test-net`

## Procedure

1. Pulled `rommapp/romm:latest` (5.5.2), `mariadb:11` (11.8.10), and `redis:7-alpine` (7.4.12).
2. Created network `romm-test-net` and volumes `romm_test_db`, `romm_test_library`,
   `romm_test_assets`, and `romm_test_config`.
3. Started MariaDB as `romm-db` with `MARIADB_DATABASE=romm`, `MARIADB_USER=romm`,
   `MARIADB_PASSWORD=romm`, and the `romm_test_db` data volume. Waited until
   `mariadb-admin ping` returned `mysqld is alive`.
4. Started `redis:7-alpine` as `romm-redis`; `redis-cli ping` returned `PONG`.
5. Started RomM as `romm-test` on `18300:8080` with the template environment
   (`DB_HOST`, `DB_NAME=romm`, `DB_USER=romm`, `DB_PASSWD=romm`, `REDIS_HOST`) and the
   library, assets, and config volumes. First boot ran the database migrations and took
   about four minutes; the log then reported `RomM is now available at http://0.0.0.0:8080`.
6. Opened http://localhost:18300 in headless Chrome (Playwright, Chrome 158).
   The app redirected to `/setup` and rendered the three-step wizard: library folder
   structure, first administrator account, and metadata providers. Completed all three
   steps (`POST /api/users` returned 201) and the app redirected to `/login`.
7. Signed in with the newly created admin account. The Home page rendered with
   "Your library is empty", the Home/Platforms/Collections/Search navigation, and the
   upload and scan actions.
8. Console check: no JavaScript page errors. The login page logs one expected
   `401 (Unauthorized)` from its unauthenticated current-user lookup before sign-in;
   the authenticated Home page loaded without errors.
9. Added a marker file at `/romm/library/roms/gba/Persistence Test.gba` and confirmed
   `/romm/config/config.yml` existed, then stopped and started `romm-test`.
10. After the restart http://localhost:18300 returned HTTP 200 within about 15 seconds.
    Signed in again with the same admin account, and the Home page reported
    "1 platform detected, 1 game detected". The marker file and config file were still
    present in their volumes.

## Result

PASS - the setup wizard completes, the first admin can sign in, and both the account and
the library persist across a container restart.

## Cleanup

Removed containers `romm-test`, `romm-db`, and `romm-redis`, volumes `romm_test_db`,
`romm_test_library`, `romm_test_assets`, and `romm_test_config`, and network
`romm-test-net`. Pulled images were kept for reuse.
