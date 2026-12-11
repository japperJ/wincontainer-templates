# WinContainers runtime test: Palworld

- Template: `Palworld` (`thijsvanloef/palworld-server-docker:latest`)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC); Docker CLI 29.9.2
- Host: Windows 11 26H2, build `10.0.26340`
- Image digest: `sha256:86fc7470949f6fcc931cb6443f61facc79bacc09e3f40d46e628d9e1ef6e56cd`
- Image ID: `sha256:d8f1c40d81b3abba1f4b43adf47a6e1e89b1d44bb83fbdc696a6ed64a24526ba`
- Game server: Palworld `v1.0.5.102999`, Steam build `25247047`

## Procedure

1. Pulled `thijsvanloef/palworld-server-docker:latest` with
   `tools.wincontainer.pull_image` (885 MB image).
2. Created network `palworld-test-net` and volume `palworld-test-data` with the
   Wincontainer MCP tools.
3. Started container `palworld-test-1` from the template's image, ports, env,
   and volume:

   ```
   ports:   8211:8211/udp,27015:27015/udp
   env:     SERVER_NAME=WinContainers,SERVER_PASSWORD=change-me,
            ADMIN_PASSWORD=change-me-admin,COMMUNITY=false
   volumes: palworld-test-data:/palworld
   network: palworld-test-net
   ```

   `COMMUNITY` is the variable the current image reads for the community
   browser; the issue text's `COMMUNITY_SERVER` name is not present in the
   image environment or upstream `.env.example`.

4. Waited for the first-run SteamCMD download (~4.5 GB in `/palworld/Pal`)
   and config generation. The container health check reported `healthy` and
   the log reached:

   ```
   Game version is v1.0.5.102999
   REST API started on port 8212
   Running Palworld dedicated server on :8211
   ```

5. Checked listeners inside the container:

   ```
   UNCONN 0 0 0.0.0.0:8211  0.0.0.0:*
   UNCONN 0 0 0.0.0.0:27015 0.0.0.0:*
   ```

   `Get-NetUDPEndpoint` on the host showed `127.0.0.1:8211` and
   `127.0.0.1:27015`. Port `8212/tcp` was deliberately not published.

6. Queried the in-container REST API to prove the server was ready:

   ```
   curl -s -u admin:change-me-admin http://127.0.0.1:8212/v1/api/info
   {
     "version": "v1.0.5.102999",
     "servername": "WinContainers",
     "description": "",
     "worldguid": "D745BE2661394F98A4F8968EE77E8651"
   }
   ```

7. Forced a save with `POST /v1/api/save` (HTTP 200). The world files were
   `/palworld/Pal/Saved/SaveGames/0/D745BE2661394F98A4F8968EE77E8651/Level.sav`
   (14,882 bytes) and `LevelMeta.sav`, with automatic backups alongside them.

8. Wrote `/palworld/persistence-marker.txt` (`2026-12-11T13:36:35Z`), stopped
   the container, and started it again. The container returned to `healthy`,
   the marker and the save files were still present, the REST API again
   reported `v1.0.5.102999` / `WinContainers`, and the log reached
   `Running Palworld dedicated server on :8211` again.

## Result

PASS - the server downloaded, generated a world, became healthy, bound UDP 8211
(game) and 27015 (query), answered its REST API, and retained the marker and
world save across a container restart.

## Limitations

- No Palworld client is available in this environment, so a client join and
  in-game movement were **not** tested. Readiness is evidenced by the
  container health check, the REST API response, the bound UDP ports, and the
  server's `Running Palworld dedicated server on :8211` log line.
- The REST API on `8212/tcp` is intentionally not published by the template;
  it was queried from inside the container with `exec_command`.
- Resource guidance: plan for at least 8 GB RAM, preferably 16 GB or more.
  Upstream recommends 16 GB minimum and 32 GB for stable operation. The test
  host exposed about 31 GB to the runtime.

## Cleanup

Removed container `palworld-test-1`, volume `palworld-test-data`, and network
`palworld-test-net`. The pulled images were kept for reuse. Existing
containers and volumes on the shared runtime were not touched.
