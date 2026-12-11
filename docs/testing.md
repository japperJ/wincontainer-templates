# Testing a Template in WinContainers

Every template must pass this manual smoke test in the WinContainers app before it is merged. CI can check YAML and metadata consistency, but it cannot replace this test.

## Prerequisites

- Windows 10 or 11 with Docker/WSL2 installed and running.
- A current WinContainers build. Record the version.
- A clean machine or VM is preferred. At minimum, make sure no existing container uses the template's `container_name` or host ports.
- Your fork or branch of this repository, or a local catalog override.

Record the environment before you start:

```powershell
winver
docker version
wsl --version
```

> **Note:** WinContainers runs Linux containers under WSLC/WSL. Host paths in Compose files must be **Windows paths** (for example `C:\Users\you\data`), not Linux paths like `/home/you/data`. Paths inside the container remain Linux paths (for example `/config`).

## 1. Point WinContainers at your catalog

Use the catalog source or override setting in WinContainers to load your fork or branch catalog instead of `main`:

- Fork/branch catalog: `https://raw.githubusercontent.com/<your-user>/wincontainer-templates/<branch>/templates.yaml`
- Or a local override, if the app supports one.

Confirm the new template appears in its category before creating anything.

## 2. Create the template from the catalog

1. Find the template by name in the catalog UI.
2. Open its details and read the metadata: access URL, credentials, volumes, setup notes.
3. Create it and compare the Compose preview with your `templates.yaml` entry.
4. Start it.

Wait for first-run initialization; some apps take several minutes.

## 3. Verify access

- **Web app:** open every documented URL in a browser. The page MUST load (no connection refused, no empty response). If credentials are documented, confirm the login page accepts them.
- **Non-HTTP service:** test the port with the appropriate client, for example:

```powershell
Test-NetConnection localhost -Port 25565
```

- Run `docker compose ps` and confirm every service is running or healthy.

## 4. First-run setup

Complete the initial setup exactly as a new user would: create the admin account, finish the wizard, accept the license, or configure the app. Note anything that differs from the documented setup notes.

## 5. Restart and persistence

1. Stop the template.
2. Start it again (or restart the container).
3. Re-open the documented URL/port.
4. Confirm your changes survived: account, settings, uploaded file, or game world.

## 6. Game server variant

Use this variant for game servers (for example Minecraft Java or Bedrock):

1. Start the server and wait for the ready message in the logs (Minecraft: `Done`).
2. Connect with the matching client **and edition** (Java client for Java, Bedrock client for Bedrock).
3. Join the world and confirm you can play (place a block, move, chat).
4. Restart the server and rejoin; confirm the world persisted.
5. Confirm the host port mapping matches the documented upstream port.

## 7. Web app variant

Use this variant for web UIs:

1. Open the documented URL in a browser and confirm the login or landing page renders.
2. Log in with the documented demo credentials, or complete first-run setup.
3. Change a setting or create an item.
4. Restart and confirm the setting or item is still there.
5. If the app exposes multiple ports, test each documented one.

## 8. Cleanup

Remove everything the test created. From the template's Compose project directory:

```powershell
docker compose down -v
```

Or stop and remove containers, networks, and volumes from the WinContainers UI. `down -v` deletes the test data, so make sure you do not need it.

- Remove pulled images if they are not reused.
- Remove any host folders created for bind mounts.

## Evidence

Attach this table (filled in) to your pull request:

| Item | Value |
| --- | --- |
| WinContainers version | |
| Windows build (`winver`) | |
| Docker version (`docker version`) | |
| WSL version (`wsl --version`) | |
| Catalog source (fork/branch/commit) | |
| Template name | |
| Test date | |
| Tester | |

Also attach:

- Screenshots of the catalog entry and the running app.
- `docker compose ps` output.
- Relevant logs from `docker compose logs`, **redacted** of secrets.

## Pass/fail record

A test **passes** only when:

- The container starts without a crash loop.
- Every documented URL/port is reachable.
- First-run setup completes.
- Data survives a restart.
- For game servers, a client can join and the world persists.

A test **fails** if any documented access does not work, the container restarts unexpectedly, data is lost, or the documented credentials do not work. Paste the logs and describe the failure in the PR; do not merge a failing template.
