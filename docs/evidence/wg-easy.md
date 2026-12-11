# WinContainers runtime test: wg-easy

- Template: `wg-easy` (`ghcr.io/wg-easy/wg-easy:latest`, v14 line)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2 (10.0.26340)
- Compose under test: the catalog entry with `51821:51821/tcp`,
  `51820:51820/udp`, `WG_HOST=localhost`, `PASSWORD=change-me`,
  `cap_add: NET_ADMIN, SYS_MODULE`, the two `net.ipv4` sysctls, and
  `wg_data:/etc/wireguard`

## Procedure

1. Pulled `ghcr.io/wg-easy/wg-easy:latest`.
2. Created network `access-test-net` and volume `wg_test_data`.
3. First start with the assigned mapping `51821:51821/tcp` and
   `51820:51820/udp` failed before creating the container:
   `Failed to map port '127.0.0.1:51821/tcp' ... WSAEACCES`. On this host the
   Windows excluded TCP range `51776-51875` covers 51821.
4. Retried with host ports `15821:51821/tcp` and `15820:51820/udp` so the port
   assignment would not block the test. The container was created but exited
   with code 1 during startup validation. No application logs were emitted.
5. Inspected the container: `HostConfig.CapAdd` was `[]`. The MCP
   `run_container` tool has no capability or sysctl options, so the template's
   `cap_add` and `sysctls` were not applied.
6. Ran a diagnostic container from the same image with `/bin/sh` as the
   entrypoint. It reported UID 0, the default Docker capability set
   (`CapEff: 00000000a80425fb`, without `NET_ADMIN` or `SYS_MODULE`),
   `/lib/modules: No such file or directory`, and
   `ip link add wg0 type wireguard` -> `RTNETLINK answers: Operation not
   permitted`.
7. The web UI on port 51821 (or the retry port 15821) never became reachable,
   so the login page could not be loaded or tested.

## Result

FAIL - the MCP runtime path cannot grant `NET_ADMIN`/`SYS_MODULE` or load the
WireGuard kernel module, so the container exits before the UI is available. The
assigned host port 51821 is also inside a Windows excluded port range on this
machine. The template Compose record includes the required capabilities and
sysctls for runtimes that support them, but the template is **not** marked as
tested.

## Cleanup

Removed containers `wg-test` and `wg-test-diag`, volume `wg_test_data`, and
network `access-test-net`. The pulled image was kept for reuse.

## Limitations

- The `run_container` MCP tool exposes no `cap_add`, `sysctl`, or
  `privileged` parameter. The failure is a runtime/tooling limitation and does
  not prove the Compose record is invalid under a full Docker Compose engine.
- No WireGuard client connection was tested; the UI and tunnel both depend on
  the missing capabilities.
- The desktop browser bridge was disconnected in this subagent session.
  Playwright-controlled Microsoft Edge was used for the other two templates,
  but there was no page to load for wg-easy.
