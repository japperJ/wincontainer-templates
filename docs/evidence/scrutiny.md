# WinContainers runtime test: Scrutiny

- Template: `Scrutiny` (`ghcr.io/analogj/scrutiny:master-omnibus`, dev-0.8.2 / master#c95b272)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2 (10.0.26340)
- Access under test: http://localhost:8087

## Procedure

1. Pulled `ghcr.io/analogj/scrutiny:master-omnibus`.
2. Created network `apps-dash-net` and volumes `scrutiny_test_config` and
   `scrutiny_test_influx`.
3. Started `scrutiny-test` on `apps-dash-net` with `8087:8080`, the config and
   InfluxDB volumes, and no device mapping.
4. The container started both the bundled InfluxDB and the Scrutiny API. Logs
   reported `Welcome to InfluxDB` and `Start the scrutiny server`.
5. Opened http://localhost:8087. The app redirected to `/web/dashboard` and
   rendered the dashboard title, navigation, temperature panel, and footer
   `master#c95b272` with no console errors on the dashboard.
6. Inspected the container: `/dev` contained only the standard virtual
   devices, and `/dev/sd*` and `/dev/nvme*` did not exist. The Wincontainer MCP
   `run_container` tool has no device parameter, so no host block device could
   be passed into the container.
7. Stopped and started `scrutiny-test`; the dashboard loaded again from
   `scrutiny_config`/`scrutiny_influx`.

## Result

FAIL for the acceptance gate - the web UI loads and survives a restart, but
WSLC cannot expose a raw block device, so Scrutiny lists no disks and cannot
read SMART data. This matches the limitation documented in the template notes:
Scrutiny needs `/dev/sdX` (plus SYS_RAWIO and udev access) and those are not
available through the current WinContainers runtime. The template is recorded
as a failed runtime test rather than a pass.

## Cleanup

Removed container `scrutiny-test`, volumes `scrutiny_test_config` and
`scrutiny_test_influx`, and network `apps-dash-net`. Browser process and
temporary screenshots were removed after the run. The pulled image was kept
for reuse.
