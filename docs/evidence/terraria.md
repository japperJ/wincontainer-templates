# WinContainers runtime test: Terraria

- Template: `Terraria` (`ryshe/terraria:latest`, digest
  `sha256:8a4f775d02ad5d2c9eedc1d175a2ae8e17e79dee5b42aa16d1f265245155bdf6`)
- Server version: TShock `6.2.1.0` (Profoundly Collaborative 3.11) on
  Terraria `1.4.5.8`, protocol 326
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2, build `10.0.26340.10147`
- Docker CLI used for Compose validation only: 29.9.2
- Compose under test: the catalog entry, with service `terraria`,
  `17777:7777`, `WORLD_FILENAME=WinContainers.wld`, `WORLD_SIZE=2`,
  `PASSWORD=change-me`, command `-autocreate 2`, and
  `terraria_data:/root/.local/share/Terraria/Worlds`

## Procedure

1. Pulled `ryshe/terraria:latest` and created network `terraria-test` and
   volume `terraria_test_data`.
2. Started `terraria-test` with only the template environment, `17777:7777`,
   and the world volume. It exited 1:

   ```text
   Environment WORLD_FILENAME specified
   Unable to locate /root/.local/share/Terraria/Worlds/WinContainers.wld and -autocreate flag is not set.
   ```

   This confirms the current image's `bootstrap.sh` reads `WORLD_FILENAME` but
   not `WORLD_SIZE` or `PASSWORD`; it does not create a world from those
   variables.

3. Recreated `terraria-test` with the documented world-creation argument,
   `-autocreate 2` (medium world), keeping the same environment and volume.
4. First start generated a medium world:

   ```text
   Creating world - Seed: 439646783, Width: 6400, Height: 1800, Evil: -1, Difficulty: 0
   ...
   Saving world data:
   Validating world save:
   Terraria Server v1.4.5.8
   Listening on port 7777
   ...
   Server started
   ```

   The world volume contained `WinContainers.wld` (6,839,953 bytes),
   `config.json`, `motd.txt`, `rules.txt`, `sscconfig.json`, `tshock.sqlite`,
   `whitelist.txt`, and `setup-code.txt`. The world sha256 was
   `1cbada7188f8e64ab542df25673d526e978c1af16e23c7bd17971e26f4e6b526`.

5. Confirmed the host mapping:

   ```powershell
   Test-NetConnection 127.0.0.1 -Port 17777   # TcpTestSucceeded: True
   Get-NetTCPConnection -LocalPort 17777 -State Listen   # 127.0.0.1:17777
   ```

   Container inspect reported `7777/tcp -> 127.0.0.1:17777`.
6. Stopped and started `terraria-test`. The restart log skipped world
   generation and printed `Loading world data:` followed by
   `Listening on port 7777` and `Server started`. The world file was still
   6,839,953 bytes with the same sha256, and host port 17777 still accepted
   TCP connections.

## Result

PASS for startup, documented TCP port binding, readiness, and persistence.
A medium world was generated on first start, the server listened on port
7777, and the same world was loaded after a restart.

Limitations, stated explicitly:

- No Terraria client is available in this environment, so no client join,
  login, or in-game test was performed. This record does not claim a client
  connection; TCP 17777 is bound and the server accepts TCP connections.
- `PASSWORD=change-me` is present in the template as requested but is not
  read by the current image. The generated
  `config.json` had `"ServerPassword": ""`, so the server starts without a
  join password. Set `Settings.ServerPassword` in
  `/root/.local/share/Terraria/Worlds/config.json` and restart before
  exposing the server. This is called out in the setup notes.
- Only TCP 7777 is published (`17777:7777`). Upstream also suggests exposing
  UDP 7777; add `17777:7777/udp` if a client or network requires it.
- The image's detached server does not shut down through TShock's `exit`
  command. A container stop was reported as `TShock was improperly shut
  down` on the next start, but the world and configuration were intact.
- The first administrator uses the one-time code in `setup-code.txt`; no
  account was created because no client was available.

## Cleanup

Removed container `terraria-test`, its named volume `terraria_test_data`, the
anonymous volumes created by the image for `/config`, `/tshock/logs`, and
`/tshock/ServerPlugins`, and network `terraria-test` through the Wincontainer
MCP. The pulled image was retained for reuse. Existing runtime containers,
networks, and volumes were left untouched.
