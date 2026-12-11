# WinContainers runtime test: Valheim

- Template: `Valheim` (`lloesche/valheim-server:latest`)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC); Docker CLI 29.9.2
- Host: Windows 11 26H2, build `10.0.26340`
- Image digest: `sha256:fde7829b12d39203e155b6209689b70234f8a27d12c4d48baf890cc2ae2c2df3`
- Image ID: `sha256:839c564bd21b2ad1ddc222a72e97142d2d6fe5856a7dc0bfafa7d6dfba59b295`
- Game server: Valheim `l-1.0.32` (network version 42), Steam build `27032955`

## Procedure

1. Pulled `lloesche/valheim-server:latest` with
   `tools.wincontainer.pull_image` (988 MB image).
2. Created network `valheim-test-net`, volume `valheim-test-config`, and
   volume `valheim-test-data` with the Wincontainer MCP tools.
3. Started container `valheim-test-1` from the template's image, ports, env, and
   volumes:

   ```
   ports:   2456:2456/udp,2457:2457/udp
   env:     SERVER_NAME=WinContainers,WORLD_NAME=WinContainers,
            SERVER_PASS=change-me,SERVER_PUBLIC=false
   volumes: valheim-test-config:/config,valheim-test-data:/opt/valheim
   network: valheim-test-net
   ```

4. Waited for the first-run Steam download (~2.1 GB in `/opt/valheim/server`).
   The log reached:

   ```
   Valheim version: l-1.0.32 (network version 42)
   Registering lobby
   Opened Steam server
   Game server connected
   ```

5. Checked listeners inside the container:

   ```
   UNCONN 0 0 0.0.0.0:2457 0.0.0.0:* users:(("valheim_server.",pid=197,fd=46))
   UNCONN 0 0       *:2456       *:* users:(("valheim_server.",pid=197,fd=16))
   ```

   `Get-NetUDPEndpoint` on the host showed `127.0.0.1:2456` and
   `127.0.0.1:2457`.

6. Confirmed world generation: `/config/worlds_local/WinContainers/` contained
   the 1.0 world files (`_main.0.fwl2`, later `_main.1.db2`, chunk and `.ok`
   files), and `/config` contained `adminlist.txt`, `bannedlist.txt`,
   `permittedlist.txt`, and `prefs`.

7. Wrote `/config/persistence-marker.txt` (`2026-12-11T13:36:35Z`), stopped the
   container, and started it again. The marker was still present and the log
   loaded the saved world:

   ```
   ZNet.LoadWorld: WinContainers (WinContainers), save number 1
   ZoneSystem.Load => Loaded 12,141 locations
   Game server connected
   ```

## Result

PASS - the server downloaded, generated and loaded the `WinContainers` world,
bound UDP 2456 (game) and 2457 (query), and retained the world and config
across a container restart.

## Limitations

- No Valheim client is available in this environment, so a client join and
  in-game movement were **not** tested. Readiness is evidenced by the server's
  own `Game server connected` / `Opened Steam server` logs and the bound UDP
  ports.
- The image's optional status HTTP server (container port 80) is disabled by
  default and is only useful with `SERVER_PUBLIC=true`. This template is
  private (`SERVER_PUBLIC=false`), so port 80 was not exposed or tested.
- The issue text listed `https://github.com/lloesche/valheim-server` as the
  website; that URL now returns 404. The project moved to
  `https://github.com/community-valheim-tools/valheim-server-docker`, which is
  the URL recorded in the template. The image name remains
  `lloesche/valheim-server:latest` as requested (upstream labels it a legacy
  mirror built from the moved repository).

## Cleanup

Removed container `valheim-test-1`, volumes `valheim-test-config` and
`valheim-test-data`, and network `valheim-test-net`. The pulled images were
kept for reuse. Existing containers and volumes on the shared runtime were not
touched.
