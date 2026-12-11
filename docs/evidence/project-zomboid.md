# WinContainers runtime test: Project Zomboid

- Template: `Project Zomboid`
  (`zicstardust/project-zomboid-dedicated-server:latest`)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2, build `10.0.26340`
- Image digest: `sha256:f32b0bde2b111dba7ffb85273f8faaebea75a855368649c78c4a02219d2f9d6b`
- Image ID: `sha256:e1e9a503a2e136643287964b60bcf67055d735f4359cd354f6670d17db410de5`
- Game server: Project Zomboid `42.22.2` (revision `3d39148846`)

## Image choice

`renegademaster/zomboid-dedicated-server` was rejected because its Docker Hub
image was last pushed in June 2024 and the repository has not been maintained
since. This template uses
`zicstardust/project-zomboid-dedicated-server` instead:

- Docker Hub repository last updated 2026-12-11 (image), source pushed
  2026-12-04.
- Public source at <https://github.com/zicstardust/project-zomboid-dedicated-server>
  with recent commits and Dependabot base-image updates.
- Uses SteamCMD App ID 380870, supports the current Build 42 stable branch,
  and persists everything under `/data`.
- Reads the requested `SERVER_NAME`, `ADMIN_USERNAME`, and `ADMIN_PASSWORD`
  variables.

## Procedure

1. Pulled `zicstardust/project-zomboid-dedicated-server:latest` with
   `tools.wincontainer.pull_image` (163 MB image).
2. Created volume `zomboid-test-data` with the Wincontainer MCP tools.
3. Started container `zomboid-test` from the template's image, ports, env, and
   volume:

   ```
   ports:   16261:16261/udp,16262:16262/udp
   env:     SERVER_NAME=WinContainers,ADMIN_PASSWORD=change-me,
            ADMIN_USERNAME=admin,TZ=UTC,MAX_RAM=4g
   volumes: zomboid-test-data:/data
   ```

4. Waited for the first-run SteamCMD download (7,180,013,985 bytes, about
   7.2 GB). The server generated the world and reached the readiness lines:

   ```
   version=42.22.2 3d39148846
   *** SERVER STARTED ****
   *** Steam is enabled
   Server is listening on port 16261 (for Steam connection) and port 16262 (for UDPRakNet connection)
   LuaNet: Initialization [DONE]
   ```

5. Verified the generated configuration and save:

   ```
   /data/Zomboid/Server/WinContainers.ini
     DefaultPort=16261, Open=true, MaxPlayers=32
   /data/Zomboid/Saves/Multiplayer/WinContainers/
     map/, chunkdata/, players.db, metagrid/, ...
   ```

   `SERVER_NAME=WinContainers` selected the `WinContainers.ini` config and the
   `Saves/Multiplayer/WinContainers` save directory.

6. Checked the host listeners with `Get-NetUDPEndpoint`:

   ```
   UDP 127.0.0.1:16261
   UDP 127.0.0.1:16262
   ```

7. Wrote `/data/persistence-marker.txt`, stopped the container, and started it
   again. After the restart the marker was still present, the save directory
   still contained the world files, and the log again reached
   `*** SERVER STARTED ****` and `LuaNet: Initialization [DONE]`.

## Result

PASS - the server downloaded, started, bound UDP 16261 and 16262, reached its
documented readiness logs, wrote a world and configuration named
`WinContainers`, and retained both across a container restart.

## Limitations

- No Project Zomboid client is available in this environment, so a client
  join and in-game movement were **not** tested. Readiness is evidenced by
  `*** SERVER STARTED ****`, the bound UDP ports, and the generated world.
- In this image build, `SERVER_NAME` names the save/config but does not change
  the in-game `PublicName`; the generated `.ini` still said `My PZ Server`.
  Edit `PublicName` in `/data/Zomboid/Server/WinContainers.ini` if the public
  server-list name matters.
- RCON on 27015/tcp is intentionally not published by the template.
- The image re-runs SteamCMD verification on every start; the restart took
  about two minutes because the 7.2 GB install is re-checked.

## Cleanup

Removed container `zomboid-test` and volume `zomboid-test-data`. The pulled
image was kept for reuse. Existing runtime containers, volumes, and networks
were not touched.
