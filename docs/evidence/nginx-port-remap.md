# WinContainers runtime test: Nginx host-port remap

- Template: `Nginx` (`nginx:latest`)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2 (10.0.26340)
- Change under test: the catalog host mapping changed from `8080:80` to
  `18080:80` as the first approved batch of the host-port policy (issue #9).

## Procedure

1. Confirmed `nginx:latest` was present in the Wincontainer image store and that
   no running container used host port 18080.
2. Started container `nginx-port-remap-test` from `nginx:latest` with
   `18080:80` on the default bridge network. No volumes or custom networks were
   created.
3. Inspected the container: `80/tcp` was published as
   `127.0.0.1:18080`, and the container state was `running`.
4. Checked `GET http://localhost:18080`: HTTP 200 with the nginx default page.
5. Loaded `http://localhost:18080` in Chromium (Playwright, headless) with
   console and page-error listeners. Result:
   - status: `200`
   - title: `Welcome to nginx!`
   - heading: `Welcome to nginx!`
   - console errors: none
   - uncaught page errors: none
   - failed requests: none

   The in-app browser was not connected to this subagent session, so the
   page-load check used a real headless Chromium as a fallback.
6. Container log confirmed
   `"GET / HTTP/1.1" 200` for the test request.
7. Stopped and removed the test container.

## Result

PASS - Nginx serves its default page on host port 18080 with no console
errors or failed requests, and the mapping is documented in the generated
metadata (`access.urls`, `access.ports`).

## Cleanup

Removed container `nginx-port-remap-test`. No volume, network, or image was
created by this test.
