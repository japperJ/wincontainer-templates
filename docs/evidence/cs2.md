# WinContainers runtime test: Counter-Strike 2

- Template: `Counter-Strike 2` (`joedwards32/cs2:latest`)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2, build `10.0.26340`
- Image digest: `sha256:2cd4287baca422201d8f9a58b7501fd7c4eee309340b8ef872d79a4d41141799`
- Image ID: `sha256:3f9177a3b195842ebaa7f49dbffff38a3ffe5f7725096906b372a6876b033dc2`
- Game server: CS2 `1.42.0.1`, server build `2000952` (VersionDate Dec 07 2026)

## Procedure

1. Pulled `joedwards32/cs2:latest` with `tools.wincontainer.pull_image`
   (3.46 GB image).
2. Created volume `cs2-test-data` with the Wincontainer MCP tools.
3. Started container `cs2-test` from the template's image, ports, env, and
   volume:

   ```
   ports:   27015:27015/tcp,27015:27015/udp,27020:27020/udp
   env:     SRCDS_TOKEN=replace-with-steam-game-server-token,
            CS2_SERVERNAME=WinContainers,CS2_PORT=27015,
            CS2_RCONPW=change-me
   volumes: cs2-test-data:/home/steam/cs2-dedicated
   ```

4. Waited for the first-run SteamCMD download: 71,071,736,214 bytes
   (about 66 GB; `du -sh` reported 67 GB in
   `/home/steam/cs2-dedicated`). The image and game files were valid.
5. Waited for the server readiness line. The log reached:

   ```
   SV:  10 player server started
   CSource2Server::GameServerSteamAPIActivated()
   Host activate: Loading (de_inferno)
   ```

   The generated `game/csgo/cfg/server.cfg` contained
   `hostname "WinContainers"`, `rcon_password "change-me"`, and
   `tv_port 27020`, proving the template environment was applied.
6. Checked host listeners with `Get-NetUDPEndpoint` / `Get-NetTCPConnection`:

   ```
   TCP 127.0.0.1:27015  (game)
   UDP 127.0.0.1:27015  (game)
   UDP 127.0.0.1:27020  (SourceTV)
   ```

7. The placeholder token was rejected by Steam. The relevant log lines were:

   ```
   Logging into Steam gameserver account with logon token 'replace-xxxxxxxxxxxxxxxxxxxxxxxx'
   AuthStatus (invalid):  Waiting  (Waiting for Steam login)
   Could not establish connection to Steam servers.
   AuthStatus (invalid):  Dependency unavailable  (Failed to connect to Steam)
   ```

   The server did not crash; it continued loading the map and starting bots.
8. Wrote `/home/steam/cs2-dedicated/persistence-marker.txt`, stopped
   `cs2-test`, and started it again. The marker and `server.cfg` were still
   present, and the log again reached `SV: 10 player server started` and
   `Host activate: Loading (de_inferno)`.

## Result

FAILED - the template requires a real `SRCDS_TOKEN`. The placeholder token
cannot authenticate to Steam, so the server is not publicly joinable even
though the container, image, port mappings, map load, and persistence all work.

This is a credential limitation, not a template or image failure: the server
started far enough to prove the Compose definition is otherwise valid.

## How to get a Steam GSLT

1. Sign in at <https://steamcommunity.com/dev/managegameservers> with a Steam
   account that owns Counter-Strike 2.
2. Create a token with **App ID 730** and a memo such as
   `WinContainers CS2`.
3. Copy the 32-character token into the template's `SRCDS_TOKEN` value, then
   recreate/restart the container.
4. Never commit the token to this repository. The catalog ships only the
   placeholder `replace-with-steam-game-server-token`.

## Limitations

- No CS2 client is available in this environment, so a client join, Steam
  server-browser visibility, and in-game play were **not** tested. With an
  invalid token, Steam login also explicitly failed.
- The first start needs about 60 GB of free disk space and downloads a very
  large server (67 GB on disk in this test); subsequent starts verify and
  update the existing files.
- SourceTV (UDP 27020) is published but disabled until `TV_ENABLE=1` is set.
- RCON was not exercised because no client/console session was used.

## Cleanup

Removed container `cs2-test` and volume `cs2-test-data`. The pulled image was
kept for reuse. Existing runtime containers, volumes, and networks were not
touched.
