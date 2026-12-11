# WinContainers runtime test: Headscale

- Template: `Headscale` (`headscale/headscale:latest`)
- Tested: 2026-12-11
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2 (10.0.26340)
- Change under test: a mounted `config.yaml` and a persistent data volume
  replace the empty `/etc/headscale` volume that made `serve` exit.

## Procedure

1. Pulled `headscale/headscale:latest`.
2. Created network `hs-test` and volume `hs_test_data`.
3. Wrote a minimal `config.yaml` and verified it with
   `headscale configtest` (exit code 0). The config needs `dns.base_domain`
   when MagicDNS is enabled, and `policy.mode`; both were missing in the first
   attempt, which made the container exit 1.
4. Started `headscale serve` with the config bind-mounted at
   `/etc/headscale/config.yaml` and `hs_test_data:/var/lib/headscale`.
5. `GET http://localhost:8081/health` returned HTTP 200; the root page also
   returned HTTP 200.
6. Ran `headscale users create testuser` and `headscale users list` inside the
   container; the user was created.
7. Stopped and started the container; `/health` returned 200 and
   `headscale users list` still showed `testuser`, proving the SQLite volume
   persists.

## Result

PASS - the template starts with a valid config, and users persist across a
restart.

## Cleanup

Removed container `hs-test`, volume `hs_test_data`, and network `hs-test`.
