# WinContainers runtime test: Rust

- Template: `Rust` (`didstopia/rust-server:latest`)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC); Docker CLI 29.9.2
- Host: Windows 11 26H2, build `10.0.26340`; 63.5 GB RAM
- Image digest: `sha256:c60a3ab044eb69019616951087834468aed478a11b449391376b23db05ddc38a`
- Image ID: `sha256:6bac0c0a0a6d4d0a5bc942badf8d1770fc56d702e85e8d388700f17c9f085c76`
- Game server: Rust `release#131693-fea648`, Unity engine `6000.3.28x1-1`,
  Steam App ID `258550`

## Procedure

1. Pulled `didstopia/rust-server:latest` with `tools.wincontainer.pull_image`
   (1.03 GB image).
2. Created volume `rust-test-data` with `tools.wincontainer.create_volume`.
3. Started container `rust-test` from the template's image, ports, environment,
   and volume:

   ```
   ports:   28015:28015/udp,28016:28016/tcp
   env:     RUST_SERVER_NAME=WinContainers,RUST_SERVER_SEED=12345,
            RUST_RCON_PASSWORD=change-me,RUST_SERVER_WORLDSIZE=3000
   volumes: rust-test-data:/steamcmd/rust
   ```

4. The image installed SteamCMD app `258550`
   (5,587,435,556 bytes, about 5.6 GB). The server then generated the
   size-3000 procedural map. `/steamcmd/rust` reached 5.4 GB and contained
   `proceduralmap.3000.12345.291.map` (17 MB), player/clan databases, and
   `proceduralmap.3000.12345.291.sav`.

5. Waited for the first startup. The server log reached:

   ```
   WebSocket RCON Started on :28016
   SteamServer Initialized
   Server startup complete
   SteamServer Connected
   [Bootstrap] completed in 1088.43s
   ```

   The first save (`proceduralmap.3000.12345.291.sav`) was written at 16:00.
   The full first start took about 19 minutes from container start, including
   the SteamCMD download and map/navmesh generation.

6. Confirmed the host bindings:

   ```
   Get-NetUDPEndpoint  -> 127.0.0.1:28015
   Get-NetTCPConnection -> 127.0.0.1:28016 (Listen)
   Test-NetConnection 127.0.0.1:28016 -> True
   ```

   Port 28016 is the image's WebSocket RCON endpoint, not an HTTP page; a plain
   HTTP GET returns no response by design.

7. Wrote `/steamcmd/rust/persistence-marker.txt`, recorded the save hash, and
   stopped the container (clean exit 0). Started it again; the log showed
   `[0.4s] Loading World`, `[3.9s] Spawning World`, a navmesh load from
   `proceduralmap.3000.12345.291.navmesh`, and `Server startup complete` after
   `[Bootstrap] completed in 1008.97s`. The marker and save were still present,
   and the save was updated by the running server.

## Result

PASS - the image installed the Rust dedicated server, generated and saved the
`WinContainers` size-3000 map (seed 12345), bound UDP 28015 (game) and TCP 28016
(WebSocket RCON), and retained the save and marker across a restart.

Measured memory after startup: about 4.3 GB RSS for `RustDedicated` and 4.6 GB
in the container cgroup. The documented 8-16 GB RAM remains the planning
minimum for a populated server; the idle test did not approach it.

## Limitations

- No Rust client is available in this environment, so a client join and
  in-game play were **not** tested. Readiness is evidenced by
  `Server startup complete`, `SteamServer Connected`, the generated save and
  navmesh files, and the bound ports.
- The first start and the restart both took about 17-19 minutes because Rust
  rebuilds prefab navmeshes. The 5.6 GB SteamCMD install and map generation are
  included in the first-start figure.
- The image tries to upload the generated map to `cdp.cloud.unity3d.com`; with
  no outbound access to that host it logs repeated
  `[Rust.MapCache] Failed to upload map file` stack traces. The errors are
  non-fatal and the server reached `Server startup complete` on both starts.
- The image exposes 28015/tcp in its metadata, but Rust clients connect on
  **UDP** 28015; the template publishes UDP only, as upstream documents. Rust+
  companion port 28082 is not published.
- RCON is WebSocket-based on 28016; `RUST_RCON_PASSWORD=change-me` is an
  insecure demo default.

## Cleanup

Removed container `rust-test` and volume `rust-test-data`. No test network was
created. Verified that no `rust-test` container or volume remained and that host
ports 28015/udp and 28016/tcp were released. The pulled image was kept for
reuse. Existing containers and volumes on the shared runtime were not touched.
