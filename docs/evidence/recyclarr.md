# WinContainers runtime test: Recyclarr

- Template: `Recyclarr` (`ghcr.io/recyclarr/recyclarr:9`, version `v9.0.0`)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 build `10.0.26340`
- Compose under test: one `recyclarr` service, no published ports, `TZ=UTC`,
  `RECYCLARR_API_KEY` (demo placeholder), `recyclarr_config:/config`

## Procedure

1. Pulled `ghcr.io/recyclarr/recyclarr:9`
   (`sha256:4973d11b18b5ef09fb226f4161eecb16434ff7e6b43c56d50fceb52fb22c66c7`).
2. Created network `apps-mediaauto-net` and volume `recyclarr_config`.
3. Ran `recyclarr --help` from the image and captured the command list:
   `serve`, `sync`, `config`, `list`, and `delete`.
4. Ran `recyclarr --version`: `v9.0.0 (Branch.master.Sha.2173aaf...)`.
5. Started container `recyclarr-test` with `TZ=UTC`, the required
   `RECYCLARR_API_KEY`, and `recyclarr_config:/config`. No host ports are
   published by the template.
6. Confirmed the internal server started, the scheduler loaded
   (`Sync schedule 0 0 * * * (UTC)`), and the container health check reported
   `healthy`. The server listens on container ports 7982 (API) and 7983
   (health/metrics), which are not exposed on the host.
7. Checked `/config`: `logs/`, `resources/`, `state/`, and
   `recyclarr-server.lock` were created, but no `recyclarr.yml` exists.
8. Attempted `recyclarr sync --preview`; it timed out on the first-run guide
   resource download and could not sync because no Sonarr/Radarr configuration
   exists.

The upstream image has no `latest` tag. The template therefore uses the
recommended major-version tag `9`.

## Result

PASS for image startup, CLI help/version, server health, and config-volume
persistence. Recyclarr runs and is ready for a configuration.

## Limitations

- A full sync requires a `config/recyclarr.yml` that references reachable
  Sonarr and Radarr instances (URL plus API key). No Sonarr or Radarr instance
  was available, so no guide data was applied.
- `recyclarr sync --preview` timed out while downloading the TRaSH guide
  resources on first run; it was not used as a pass criterion.
- Recyclarr has no published web UI in this template. The version 9 image does
  run an internal management/API server, but ports 7982/7983 stay inside the
  container.

## Cleanup

Removed `recyclarr-test`, volume `recyclarr_config`, and network
`apps-mediaauto-net`. The pulled image was kept for reuse.
