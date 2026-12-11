# WinContainers runtime test: Kopia

- Template: `Kopia` (`kopia/kopia:latest`, v0.23.1)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows `10.0.26340` (Windows 11 26H2)
- Test container: `kopia-test`, container port 51515
- Volumes: `kopia_config:/app/config`, `kopia_cache:/app/cache`,
  `kopia_logs:/app/logs`

## Procedure

1. Pulled `kopia/kopia:latest` (digest
   `sha256:89fd95ee2942880ca00eae964266958a394421ddbdf69bca62e38afc55f5900e`).
2. Created network `apps-files-net` and the three volumes above.
3. Tried the assigned mapping `51515:51515`. WSLC failed with
   `WSAEACCES` ("An attempt was made to access a socket in a way forbidden by
   its access permissions"). `netsh interface ipv4 show excludedportrange
   protocol=tcp` shows the host has excluded `51509-51608`, which contains
   51515. A direct `TcpListener` bind on 127.0.0.1:51515 failed the same way.
   For the smoke test only, the container was started as `15151:51515`.
   The catalog entry keeps the required `51515:51515` mapping.
4. The issue command `server --insecure ...` exited with code 1 and no output
   on this image. `kopia --version` reports `0.23.1`; `kopia server --help`
   lists `server start` as the command that starts the server. The container
   was started with
   `server start --insecure --address=0.0.0.0:51515 --server-username=admin
   --server-password=change-me`, and it stayed `running`. The template uses
   this `server start` form.
5. Requested http://localhost:15151/ without credentials: `401 Unauthorized`.
   The server UI is protected by HTTP Basic authentication, not a form login.
6. Requested http://localhost:15151/ with `admin:change-me`: `200`, 1,112-byte
   Kopia UI document with `<title>KopiaUI v0.23.1</title>` and the
   `kopia-csrf-token` meta tag. A wrong password returned `401`.
7. No repository was created and no restart/persistence pass was completed.
   The stack was removed at the end of the session as requested, so volume
   persistence was not checked across a restart.

## Result

**BLOCKED / not passed start-to-finish.** The Kopia UI loads and the configured
server credentials authenticate successfully, but on host port 15151 rather
than the assigned 51515, and restart persistence is missing. The template is
recorded as `failed` in `templates.tests.yaml`.

## Known limitations

- `--insecure` disables TLS. Use a TLS-terminating reverse proxy before
  exposing the UI/API beyond localhost.
- `admin` / `change-me` is an insecure demo password from the template.
- On hosts where 51515 is inside a Windows/Hyper-V excluded port range,
  WinContainers cannot publish it; the host side must be remapped.

## Cleanup

Removed `kopia-test`, volumes `kopia_config`, `kopia_cache`, `kopia_logs`, and
network `apps-files-net`. Pulled images were kept for reuse.
