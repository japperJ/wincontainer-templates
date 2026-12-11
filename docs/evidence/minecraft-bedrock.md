# WinContainers runtime test: Minecraft Bedrock

- Template: `Minecraft Bedrock` (`itzg/minecraft-bedrock-server:latest`, digest `sha256:dbae8bd80befcf1b289de59834cecfbe33303cd64f2b58e1dafba6addb1db3a5`)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2, build 10.0.26340.10147
- Docker CLI used for Compose validation only: Docker Desktop 4.97.0, Engine 29.9.2
- Compose under test: the catalog entry, with service `bedrock`,
  `19132:19132/tcp`, `19140-19155:19140-19155/udp`,
  `SERVER_UDP_PORTS=19140-19155`, and `minecraft_bedrock_data:/data`

## Procedure

1. Pulled `itzg/minecraft-bedrock-server:latest`. The image was built
   2026-11-27; the server software is downloaded from Mojang at container
   startup.
2. Created network `mc-test` and volume `mc_test_data`.
3. Started `mc-bedrock-test` on `mc-test` with the template environment
   (`EULA=TRUE`, `SERVER_NAME=WinContainers`, `GAMEMODE=survival`,
   `DIFFICULTY=normal`, `SERVER_UDP_PORTS=19140-19155`), the TCP 19132 and UDP
   19140-19155 mappings, and `mc_test_data:/data`.
4. Startup logs reported Bedrock `1.26.70.3`, `Game mode: 0 Survival`,
   `Difficulty: 2 NORMAL`, `Accepting clients on [::]:19132`, and
   `Server started.` `server.properties` contained
   `server-name=WinContainers`, `gamemode=survival`, `difficulty=normal`,
   `allow-list=true`, `server-port=19132`, and
   `server-udp-ports=19140-19155`.
5. Tested the NetherNet TCP handshake endpoint:

   ```powershell
   Invoke-WebRequest -Uri 'http://localhost:19132/v1/join' -UseBasicParsing
   ```

   Result: HTTP 200, `Content-Type: application/json`:

   ```json
   {"name":"WinContainers","protocol":2259,"version":"1.26.70","level":"Bedrock level","players":0,"maxPlayers":10,"gameType":0}
   ```

6. Confirmed the host mappings. `Get-NetTCPConnection -LocalPort 19132`
   showed `127.0.0.1:19132` in `Listen` state, and
   `Get-NetUDPEndpoint -LocalPort 19140,19141,19155` showed the UDP ports
   bound. The container inspect output lists every host mapping from
   `19140/udp` through `19155/udp` plus `19132/tcp`.
7. Ran the image health check inside the container:

   ```text
   mc-monitor status-bedrock --host 127.0.0.1 --port 19132
   127.0.0.1:19132 : version=1.26.70 online=0 max=10
   ```

   The container health status changed from `starting` to `healthy` after the
   60-second start period. Five health-check executions all exited 0.
8. Created `/data/persist-check.txt`, then stopped and started
   `mc-bedrock-test`. The restart log said `LOADING VANILLA WORLD` (the first
   start said `CREATING VANILLA WORLD`), the marker file was still present,
   and `/data/worlds/Bedrock level/` still contained `level.dat`,
   `level.dat_old`, `levelname.txt`, and `db/`. The `level.dat` hash changed
   from `b75674...bde76` to `9850fa...c966d` because the server saved the
   world during shutdown/startup; the world itself survived.
9. After the restart, `http://localhost:19132/v1/join` again returned HTTP 200
   with the same server name, version, and player count.

## Result

PASS for startup, documented access, readiness, and persistence. The NetherNet
TCP signaling endpoint responded with the configured server name and the
server's version/player count, and the world survived a container restart.

Limitations, stated explicitly:

- No Minecraft Bedrock client is available in this environment, so no client
  join or in-game UDP gameplay test was performed. This record does not claim
  a client connection. The UDP 19140-19155 range is published and the server is
  configured to allocate gameplay ports from it, but per-client UDP sockets
  only exist during a client session.
- The allow list is enabled by default and was empty (`ALLOW LIST WARNING` in
  the logs), so a real player must be added (`allowlist add` or
  `ALLOW_LIST_USERS`) or `ALLOW_LIST=false` must be set before anyone can join.
- The template sets `SERVER_UDP_PORTS=19140-19155`. On a Docker bridge network
  where clients cannot reach the advertised container address, the setup notes
  explain the host-LAN-IP form
  (`192.168.1.10:19140-19155:19140-19155`).

## Cleanup

Removed container `mc-bedrock-test`, volume `mc_test_data`, and network
`mc-test` through the Wincontainer MCP. The pulled image was retained for
reuse. Existing runtime containers, networks, and volumes were left untouched.
