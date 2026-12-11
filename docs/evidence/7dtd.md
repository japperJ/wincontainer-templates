# WinContainers runtime test: 7 Days to Die

- Template: `7 Days to Die` (`vinanrra/7dtd-server:latest`)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2, build `10.0.26340`
- Image digest: `sha256:61f1fe9ba2328cd708eec520e7bdfbf7c5f33f797f1de3128b8d2aa40085dfe0`
- Image ID: `sha256:d72542ffb9b6155fd839524a9b85c73898a3535919b3d9ff66571751466076cb`
- Game server: 7 Days to Die `V 3.5.0 (b16)`, LinuxServer 64 Bit

## Procedure

1. Pulled `vinanrra/7dtd-server:latest` with
   `tools.wincontainer.pull_image` (1.21 GB image).
2. Created volume `7dtd-test-data` with the Wincontainer MCP tools.
3. Started container `7dtd-test` from the template's image, ports, env, and
   volume:

   ```
   ports:   26900:26900/tcp,26900:26900/udp,26901:26901/udp,
            26902:26902/udp,26903:26903/udp
   env:     START_MODE=1,VERSION=stable,SAVE_NAME=WinContainers,
            PUID=1000,PGID=1000,TimeZone=UTC,BACKUP=NO,MONITOR=NO
   volumes: 7dtd-test-data:/home/sdtdserver/.local/share/7DaysToDie
   ```

   The issue's requested volume target `/app/data` does not exist in this
   image. Upstream documents
   `/home/sdtdserver/.local/share/7DaysToDie/` for world saves, which is the
   path used by the template. The image also declares anonymous volumes for
   `serverfiles`, `log`, `lgsm/backup`, and the LinuxGSM config directory.

4. Waited through the first-run SteamCMD download (~17.1 GB). The server
   installed, generated the `Navezgane` world, and reached the readiness lines:

   ```
   StartGame done
   [Steamworks.NET] GameServer.Init successful
   [Steamworks.NET] Making server public
   [Steamworks.NET] GameServer.LogOn successful
   ```

5. Verified the save layout and configuration:

   ```
   /home/sdtdserver/.local/share/7DaysToDie/Saves/Navezgane/MyGame/
     main.ttw, Region/, ConfigsDump/
   serverfiles/sdtdserver.xml:
     GameWorld=Navezgane, WorldGenSeed=MyGame, ServerPort=26900
   ```

   The requested `SAVE_NAME=WinContainers` was set during the test but had no
   effect: the world and save directory remained `Navezgane/MyGame`. The image
   does not read `SAVE_NAME` (it is not in the Dockerfile, entrypoint, or
   upstream parameter table), so the template omits the inert variable. To
   rename the world, edit `GameWorld`/`WorldGenSeed` in
   `/home/sdtdserver/serverfiles/sdtdserver.xml`.

6. Checked host listeners with `Get-NetUDPEndpoint` / `Get-NetTCPConnection`:

   ```
   TCP 127.0.0.1:26900
   UDP 127.0.0.1:26900, 26901, 26902, 26903
   ```

   `26900/tcp` is the game port; `26900-26902/udp` are used by the game and
   Steam query, and `26903/udp` is published to complete the requested
   26900-26903 range.

7. Wrote `persistence-marker.txt` in
   `Saves/Navezgane/MyGame/`, stopped the container, and started it again.
   After the reload the marker was still present, `main.ttw` was rewritten by
   the save, and the log again reached `StartGame done` and
   `GameServer.LogOn successful`.

## Result

PASS - the server downloaded, generated and loaded a Navezgane world, bound
TCP 26900 and UDP 26900-26903, reached its documented readiness logs, and
retained the world and marker across a container restart.

## Limitations

- No 7 Days to Die client is available in this environment, so a client join
  and in-game movement were **not** tested. Readiness is evidenced by
  `StartGame done`, `GameServer.LogOn successful`, and the bound ports.
- The first start downloads about 17 GB; the reload after restart took about
  nine minutes while the CS2 test was also downloading, so allow several
  minutes before assuming a restart has failed.
- `wslc`'s stop returned exit code 137 after the LinuxGSM stop command was
  invoked, so the shutdown was not given LinuxGSM's full two-minute window.
  The marker and world survived, and the template sets
  `stop_grace_period: 2m` for Compose users. Stop the server from the in-game
  console or allow a graceful shutdown when possible.
- The requested `SAVE_NAME` environment variable is not supported by the
  upstream image; see step 5.

## Cleanup

Removed container `7dtd-test`, the named volume `7dtd-test-data`, and the four
anonymous volumes the container created (`serverfiles`, `log`, `lgsm/backup`,
and `lgsm/config-lgsm/sdtdserver`). The pulled image was kept for reuse.
Existing runtime containers, volumes, and networks were not touched.
