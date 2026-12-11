# WinContainers runtime test: Flowise

- Template: `Flowise` (`flowiseai/flowise:latest` + `postgres:16-alpine`)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2, build 10.0.26340
- Compose under test: the catalog entry (`18333:3000`, bundled PostgreSQL,
  `flowise_data:/home/node`, `flowise_db:/var/lib/postgresql/data`)

## Why PostgreSQL is bundled

`flowiseai/flowise:latest` is Flowise 3.1.2. A first attempt with the default
SQLite session store crashed at startup:

```text
[ERROR]: TypeError: this.db.exec is not a function
  at new SQLiteStore (connect-sqlite3/lib/connect-sqlite3.js:56:17)
  at initializeDBClientAndStore (.../SessionPersistance.js:96:23)
```

This is a known Flowise 3.x image defect with SQLite. The template therefore
sets `DATABASE_TYPE=postgres` and starts a small `postgres:16-alpine` service.
With that database the same image starts and serves the UI.

## Volume path

The image runs as the `node` user (UID 1000). `/home/node/.flowise` does not
exist in the image, so a fresh named volume mounted directly at that path is
created root-owned and the app cannot write to it. Mounting the volume at
`/home/node` makes Docker initialize the volume with the image directory's
`node` ownership. Flowise stores its files in `/home/node/.flowise`.

## Procedure

1. Pulled `flowiseai/flowise:latest`
   (digest `sha256:cf880b17b1290fbaebebc76c33954bde67b3775aff95feec72a1d060cc81e43d`)
   and used the already-present `postgres:16-alpine`.
2. Created network `flowise-test-net`, volumes `flowise_test_data` and
   `flowise_test_db`, and started PostgreSQL as `flowise-test-db` with
   database/user `flowise` and password `change-me`.
3. Started Flowise as `flowise-test` on `18333:3000` with the PostgreSQL
   environment variables. The log reported successful initialization and:

   ```text
   [server]: Flowise Server is listening at :3000
   ```

4. Verified the schema in PostgreSQL: 30 public tables including `user`,
   `organization`, `chat_flow`, `credential`, and `workspace`.
5. Loaded http://localhost:18333 in headless Chromium (Playwright). The first
   visit redirected to `/organization-setup`; the setup form rendered with no
   console errors. Created the first administrator:

   - Name: `Admin`
   - Email: `admin@example.com`
   - Password: `Change-me1!`

   After signing up, the dashboard rendered (`Chatflows`, `Agentflows`,
   `Executions`, `Credentials`, and related navigation). The UI shows a
   "We're sunsetting Flowise" notice.
6. In PostgreSQL, `select count(*) from "user"` returned `1`, confirming the
   account was written to the bundled database.
7. Stopped and started both containers. A fresh browser context reached
   `/signin`; logging in with the account above returned to the dashboard with
   no console errors. The account and database survived the restart.

## Result

PASS for startup, first-run setup, browser access, PostgreSQL persistence, and
restart/login.

Not verified: building or running an LLM flow. No provider credentials were
configured, so no model was called.

## Important deviation from the initial scope

- `FLOWISE_USERNAME` and `FLOWISE_PASSWORD` are ignored by Flowise 3.x; the
  image contains no references to them. The template therefore does not set
  them and documents first-run account creation instead.
- The volume is mounted at `/home/node`, not `/root/.flowise`, for the
  permission reason described above.
- SQLite is not usable with this image; the bundled PostgreSQL service is
  required.

## Limitations

- Flowise is being sunset upstream. Future image updates may remove the
  current UI or stop publishing.
- The demo database password `change-me` must be changed before any shared use.
- The image logs non-fatal module warnings for the AWS Bedrock node
  (`Cannot find module '@smithy/eventstream-codec'`) and a LangChain uuid
  import. They did not prevent startup or UI use, but the Bedrock node may not
  work.

## Browser note

The in-app browser reported `[browser.disconnected]` during this test. Pages
were loaded in headless Chromium through Playwright on the same host, with
console capture. Screenshots were saved outside the repository.

## Cleanup

Removed containers `flowise-test` and `flowise-test-db`, volumes
`flowise_test_data` and `flowise_test_db`, and network `flowise-test-net`.
The pulled images were kept for reuse.
