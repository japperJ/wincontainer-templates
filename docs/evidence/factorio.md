# WinContainers runtime test: Factorio

- Template: `Factorio` (`factoriotools/factorio:latest`, digest
  `sha256:ddf3b123a191210be3a4c5a998c9462ec901de7c180ed5689af2e64f4e1cc77f`)
- Server version: Factorio `2.1.26` (build 88119, linux64, headless, space-age)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2, build `10.0.26340.10147`
- Docker CLI used for Compose validation only: 29.9.2
- Compose under test: the catalog entry, with service `factorio`,
  `34197:34197/udp`, `27016:27015/tcp`,
  `GENERATE_NEW_SAVE=true`, `SAVE_NAME=WinContainers`,
  `UPDATE_MODS_ON_START=false`, and `factorio_data:/factorio`

## Procedure

1. Pulled `factoriotools/factorio:latest` (image version `2.1.26`).
2. Created network `factorio-test` and volume `factorio_test_data`.
3. Started `factorio-test` on `factorio-test` with the template environment,
   the UDP 34197 and TCP 27016-to-27015 mappings, and
   `factorio_test_data:/factorio`.
4. The first start created the world and started the server:

   ```text
   Info Create.cpp:32: Creating new map /factorio/saves/WinContainers.zip
   Info UDPSocket.cpp:38: Opening socket at (IP ADDR:({0.0.0.0:34197}))
   Info UDPSocket.cpp:102: Socket bound to (IP ADDR:({0.0.0.0:34197}))
   Hosting game at IP ADDR:({0.0.0.0:34197})
   Info RemoteCommandProcessor.cpp:119: Starting RCON interface at IP ADDR:({0.0.0.0:27015})
   ```

   `rcon /version` returned `2.1.26`. The generated save was
   `/factorio/saves/WinContainers.zip`, 474,764 bytes, sha256
   `9ae27e7b9d6a2ad7a74a01f8ce4f6875795bd9e6f64aed65f7eebd783ec1f1d3`.

5. Confirmed the host mappings:

   ```powershell
   Get-NetUDPEndpoint -LocalPort 34197   # 127.0.0.1:34197
   Get-NetTCPConnection -LocalPort 27016 -State Listen   # 127.0.0.1:27016
   ```

   Container inspect reported `34197/udp -> 127.0.0.1:34197` and
   `27015/tcp -> 127.0.0.1:27016`.

6. The image health check (RCON `rcon /players count`) reached `healthy`.
   Observed health-check executions exited 0.
7. Stopped the container. The shutdown log showed
   `Saving progress: 100.000000%` and exited 0.
8. Started `factorio-test` again. The restart log showed
   `Loading map /factorio/saves/WinContainers.zip` (not
   `Creating new map`), the save was 475,158 bytes (the shutdown save
   rewrote it), `rcon /version` still returned `2.1.26`, and the server
   again logged `Hosting game at IP ADDR:({0.0.0.0:34197})`.

## Result

PASS for startup, documented port bindings, readiness, health check, and
persistence. The world was created on first start, the server listened on
UDP 34197 with RCON on TCP 27015, and the same save was loaded after a
restart.

Limitations, stated explicitly:

- No Factorio client is available in this environment, so no client join or
  in-game UDP gameplay test was performed. This record does not claim a
  client connection; UDP 34197 is bound and published.
- Server listing is not configured. The log reports
  `Matching server connection failed: Error when creating server game:
  Missing token` because no Factorio.com username/token is supplied; private
  direct-IP play does not need it.
- Docker's userland proxy reports the public address with a translated
  source port (`87.104.94.60:58483` on this host). This affects public server
  browser listings, not the documented host port mapping. Set
  `--userland-proxy=false` on the Docker daemon if public listing is needed.
- No mods are installed and `UPDATE_MODS_ON_START=false` avoids requiring
  Factorio.com credentials.

## Cleanup

Removed container `factorio-test`, volume `factorio_test_data`, and network
`factorio-test` through the Wincontainer MCP. The pulled image was retained
for reuse. Existing runtime containers, networks, and volumes were left
untouched.
