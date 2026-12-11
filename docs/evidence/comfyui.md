# WinContainers runtime test: ComfyUI

- Template: `ComfyUI` (`ghcr.io/ai-dock/comfyui:latest-cpu`)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2, build 10.0.26340
- Compose under test: the catalog entry (`18330:8188`, `comfyui_data:/workspace`, `WEB_ENABLE_AUTH=false`, `WORKSPACE=/workspace/`)

## Image selection

The scoped image `ghcr.io/ai-dock/comfyui:latest` was pulled (digest
`sha256:9f99d5383690f85f3f8eb8ccdde41ca3edfbfaecf41dcf53291741c1e8db297e`).
It is the CUDA build and **cannot start on a CPU-only host**: the ComfyUI
process exited with

```text
RuntimeError: Found no NVIDIA driver on your system.
```

The template therefore uses `ghcr.io/ai-dock/comfyui:latest-cpu`
(digest `sha256:617f43dfe01bdb33487472d01998a6153dec33e8c6195f35d2434c6f1dd6e36b`).
That tag started successfully on the same host. This makes the template usable
without a GPU; users with an NVIDIA GPU can switch the image to `:latest`.

## Procedure

1. Pulled both images (`:latest` 492 s, `:latest-cpu` 95 s).
2. Created volume `comfyui_test_data` and started the CPU image as
   `comfyui-test` with `18330:8188`, `WEB_ENABLE_AUTH=false`,
   and the volume at `/workspace`.
3. Confirmed the ComfyUI server started. Its log reports:

   ```text
   Total VRAM 31859 MB, total RAM 31859 MB
   pytorch version: 2.4.1+cpu
   Set vram state to: DISABLED
   Device: cpu
   Starting server
   To see the GUI go to: http://127.0.0.1:18188
   ```

   The container's Caddy front end publishes port 8188 to the ComfyUI
   backend on 18188. Note that with `WEB_ENABLE_AUTH=true` the front end
   redirects to the ai-dock service portal on port 1111, which this
   one-port template does not publish; `WEB_ENABLE_AUTH=false` is required
   for the documented URL to work.
4. Loaded http://localhost:18330 in headless Chromium (Playwright). The page
   returned HTTP 200 with title `ComfyUI` and rendered the node canvas,
   Queue Prompt, Manager, and Share controls. There were no page errors or
   JavaScript exceptions. Two expected 404s were logged for
   `/api/userdata/workflows%2F.index.json` until the first workflow is saved.
5. Added `WORKSPACE=/workspace/` and restarted. `/opt/ComfyUI` became a
   symlink to `/workspace/ComfyUI` and the workspace was populated (about
   73 MB of application code). This is required for model persistence.
6. Wrote `/workspace/persist-check.txt`, stopped and started the container,
   and confirmed the marker plus `/workspace/ComfyUI/models/checkpoints`
   were still present. http://localhost:18330 returned HTTP 200 again.

## Result

PASS for startup, browser access, and volume persistence with the CPU image.

Not verified: actual image generation. No checkpoint or other AI model was
downloaded, and no prompt was queued. The app version reported by the UI was
ComfyUI front end `1.2.47`; the backend log reports revision 2652 (v0.2.2,
2024-09-05) with ComfyUI-Manager `2.51.2`.

## Limitations

- `:latest` requires an NVIDIA GPU/driver; only `:latest-cpu` was verified.
- No model is included. Checkpoint sizes are large (SD 1.5 roughly 2-7 GB,
  SDXL roughly 6.5 GB, FLUX roughly 12-24 GB), and CPU inference is slow.
- The template publishes a localhost-only port with authentication disabled;
  expose it only through an authenticated reverse proxy.
- The ai-dock image is based on an older ComfyUI revision. ComfyUI-Manager
  can install custom nodes, but custom-node compatibility was not tested.

## Browser note

The in-app browser reported `[browser.disconnected]` during this test. Pages
were loaded in headless Chromium through Playwright on the same host, with
console and failed-request capture. Screenshots were saved outside the
repository.

## Cleanup

Removed container `comfyui-test` and volume `comfyui_test_data`. The pulled
images were kept for reuse.
