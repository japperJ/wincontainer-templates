# WinContainers runtime test: ARK: Survival Evolved

- Template: `ARK: Survival Evolved` (`hermsi/ark-server:latest`)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC); Docker CLI 29.9.2
- Host: Windows 11 26H2, build `10.0.26340`; 63.5 GB RAM, about 21 GB free before the test
- Image digest: `sha256:f4f846ebf0f7630138c62ae7a50dcfab41a0937d4f3222da2429864b4970c4bc`
- Image ID: `sha256:eddce21988038cc4b58ead3d8660f157c7fad364276c99f649f1bf6302daa29a`
- Game server: ARK: Survival Evolved `v361.7`, Steam build `21241282`

## Procedure

1. Pulled `hermsi/ark-server:latest` with `tools.wincontainer.pull_image`
   (670 MB image).
2. Created volume `ark-test-data` with `tools.wincontainer.create_volume`.
3. Started container `ark-test` from the template's image, ports, environment,
   and volume:

   ```
   ports:   7777:7777/udp,7778:7778/udp,27015:27015/udp
   env:     SESSION_NAME=WinContainers,SERVER_PASSWORD=change-me,
            ADMIN_PASSWORD=change-me-admin,MAX_PLAYERS=8
   volumes: ark-test-data:/app
   ```

4. The entrypoint found no server files and installed SteamCMD app `376030`
   (22,942,306,343 bytes, about 22.9 GB). The download and install completed in
   about five minutes; `/app` grew to 22 GB. The server process then started:

   ```
   2026-12-11 15:19:07: Running /app/server/ShooterGame/Binaries/Linux/ShooterGameServer
     TheIsland?RCONEnabled=True?RCONPort=27020?SessionName=WinContainers
     ?Port=7777?QueryPort=27015?ServerPassword=change-me
     ?ServerAdminPassword=change-me-admin?MaxPlayers=8...
   2026-12-11 15:19:49 [INFO] (main) Server is up
   ```

5. Waited for the first world load. `TheIsland.ark` was written at 15:34:47
   (36,080,294 bytes), about 15 minutes after the server process started. The
   image healthcheck reported `healthy: running main` throughout.

6. Ran the bundled arkmanager status command inside the container:

   ```
   Server running:  Yes
   Server PID:  331
   Server listening:  Yes
   Server Name: WinContainers - (v361.7)
   Steam Players: 0 / 8
   Server online:  Yes
   Server build ID:  21241282
   ```

7. Confirmed the host bindings with `Get-NetUDPEndpoint`:

   ```
   127.0.0.1:7777
   127.0.0.1:7778
   127.0.0.1:27015
   ```

8. Wrote `/app/persistence-marker.txt`, recorded the save hash, and stopped the
   server with `arkmanager stop @main` (`World Saved`). The container exited 0.
   Started the container again; it skipped the install (`Already installed`),
   loaded the existing world, and returned to `Server online: Yes`. The marker
   was still present and `TheIsland.ark` remained in
   `/app/server/ShooterGame/Saved/SavedArks/`.

## Result

PASS - the image downloaded and installed the ARK dedicated server, generated
and saved `TheIsland`, bound UDP 7777 (game), 7778 (raw socket), and 27015
(Steam query), and retained the world, configuration, and marker across a
restart.

Measured memory after world load: about 6.1 GB RSS for the server process and
7.9-11.4 GB in the container cgroup (the higher figure includes page cache from
the install). The documented 15-20 GB RAM and 50 GB+ disk remain the planning
minimum for a populated server, updates, and backups.

## Limitations

- No ARK client is available in this environment, so a client join and in-game
  play were **not** tested. Readiness is evidenced by `Server online: Yes`,
  `Server listening: Yes`, the generated world save, and the bound UDP ports.
- This image runs **ARK: Survival Evolved (ASE)** only. ARK: Survival Ascended
  (ASA) uses different server software and is not supported by
  `hermsi/ark-server`. The template is named for Evolved for that reason.
- The first start downloads about 23 GB and took about 21 minutes from
  container start to the first world save on this host. Slower disks or
  networks will take longer.
- UDP 27015 is shared with the CS2 and Palworld templates. Only one of those
  servers can run at a time with the default mappings.
- RCON 27020/tcp is enabled inside the image but intentionally not published;
  the template exposes only the ports approved for this pack.
- `https://github.com/hermsi/ark-server` returns 404. The maintained repository
  is `https://github.com/Hermsi1337/docker-ark-server`, which is the URL
  recorded in the template.

## Cleanup

Removed container `ark-test` and volume `ark-test-data`. No test network was
created. Verified that no `ark-test` container or volume remained and that host
ports 7777, 7778, and 27015 were released. The pulled image was kept for reuse.
Existing containers and volumes on the shared runtime were not touched.
