# WinContainers runtime test: Restic REST Server

- Template: `Restic REST Server` (`restic/rest-server:latest`, v0.15.0)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows `10.0.26340` (Windows 11 26H2)
- Test container: `restic-test` on 18251:8000
- Volume: `restic_data:/data`
- Environment: `OPTIONS=--no-auth`
- Backup client: `restic/restic:latest`, restic 0.20.0

## Procedure

1. Pulled `restic/rest-server:latest` (digest
   `sha256:5922067eb6f1ed8a632bc56101677ab4968a3b88a28806423e95ebb5eeecdebb`)
   and `restic/restic:latest` for the CLI.
2. Created network `apps-files-net`, volume `restic_data`, and started
   `restic-test` with `18251:8000`, `OPTIONS=--no-auth`, and the volume mount.
   The container reported `running`.
3. Checked the HTTP endpoint. `GET http://localhost:18251/` returns `405
   Method Not Allowed`: rest-server deliberately has no root page. Before a
   repository exists, `GET /demo/config` returns `404`.
4. Started `restic-cli-test` (restic 0.20.0) on `apps-files-net` and ran a full
   round trip against `rest:http://restic-test:8000/demo/`:
   - `restic init` created repository `2bf294ad3a`.
   - `restic backup /tmp/backup` stored one 42-byte file as snapshot
     `d92a908d`.
   - `restic snapshots` listed the snapshot.
   - `restic restore latest --target /tmp/restore` restored it, and the
     restored file contained the expected text.
   - `restic check` reported "no errors were found".
5. Rechecked HTTP after initialization: `GET /demo/config` returns `200` with
   a 155-byte config, and `GET /demo/snapshots/` returns `200` with 68 bytes.
   No credentials were sent, confirming `--no-auth` is active.
6. No restart/persistence pass was completed. The stack was removed at the end
   of the session as requested, so the repository was not checked across a
   restart.

## Result

**Functional backup/restore PASS; acceptance BLOCKED.** Repository creation,
backup, snapshot listing, restore, integrity check, and unauthenticated HTTP
access all worked. The template is recorded as `failed` in
`templates.tests.yaml` because restart persistence is missing.

## Known limitations

- `--no-auth` is intentional for this demo and leaves every repository open to
  anyone who can reach port 18251. Enable htpasswd authentication before any
  non-local exposure.
- Clients must use a repository path such as
  `rest:http://localhost:18251/<repo>/`; the bare root URL is not a repository.

## Cleanup

Removed `restic-test`, `restic-cli-test`, volume `restic_data`, and network
`apps-files-net`. Pulled images were kept for reuse.
