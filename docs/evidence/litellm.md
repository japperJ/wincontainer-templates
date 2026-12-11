# WinContainers runtime test: LiteLLM

- Template: `LiteLLM` (`ghcr.io/berriai/litellm:main-latest`)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2, build 10.0.26340
- Compose under test: the catalog entry (`18332:4000`,
  `LITELLM_MASTER_KEY=sk-change-me`, `litellm_config:/app/config`)

## Procedure

1. Pulled `ghcr.io/berriai/litellm:main-latest`
   (digest `sha256:54285b0f73689b1e1cc6788d9880d494a17e7460a962c84df94596f75d260cee`).
   The image reports `LITELLM_RELEASE_TAG=v1.115.0-dev.1` and runs as UID
   65532.
2. Created volume `litellm_test_config` and started `litellm-test` with
   `18332:4000` and only `LITELLM_MASTER_KEY=sk-change-me`.
3. Checked the endpoints from inside the container:

   | Endpoint | Result |
   | --- | --- |
   | `GET /health/liveliness` | HTTP 200 `"I'm alive!"` |
   | `GET /health` (no key) | HTTP 401 |
   | `GET /health` (Bearer `sk-change-me`) | HTTP 500 |
   | `GET /v1/models` (no key) | HTTP 401 |
   | `GET /v1/models` (Bearer `sk-change-me`) | HTTP 200 `{"data":[],"object":"list"}` |
   | `GET /` | HTTP 200, Scalar API reference page |
   | `GET /ui/` | HTTP 200, LiteLLM Dashboard login page |

4. Loaded http://localhost:18332/ in headless Chromium (Playwright). The page
   returned HTTP 200 with title `LiteLLM API` and rendered the API reference
   navigation and endpoint groups. There were no page errors and no console
   errors.
5. Loaded http://localhost:18332/ui/. The login page rendered, but the browser
   logged 401, 404, and 500 responses. `/health` also returns 500 because no
   models are configured; the Admin UI needs a database and provider
   configuration to be useful.
6. Stopped and started the container. `/v1/models` with the master key again
   returned HTTP 200 with an empty data array, confirming the master-key
   configuration survived.

## Result

PASS for startup, API reference page, authenticated `/v1/models`, and restart.

Not verified: proxying a real model. No provider key, model list, or database
was configured. `/v1/models` is intentionally empty, and `/health` returns 500
until at least one model exists.

## Limitations

- Provider keys and a model configuration are required before the gateway can
  answer chat or completion requests.
- The Admin UI (`/ui/`) cannot log in without a database. The template does not
  bundle Postgres. Add `DATABASE_URL` and a Postgres service to enable the UI.
- `/health` is a model-aware health check and returns 500 with no models;
  `/health/liveliness` is the process check.
- The config volume is root-owned while the process runs as UID 65532. Mount a
  read-only config file rather than expecting the proxy to write there.

## Browser note

The in-app browser reported `[browser.disconnected]` during this test. Pages
were loaded in headless Chromium through Playwright on the same host, with
console capture. Screenshots were saved outside the repository.

## Cleanup

Removed container `litellm-test` and volume `litellm_test_config`. The pulled
image was kept for reuse.
