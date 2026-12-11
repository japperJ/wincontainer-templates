# WinContainers runtime test: faster-whisper

- Template: `faster-whisper` (`lscr.io/linuxserver/faster-whisper:latest`)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2, build 10.0.26340
- Compose under test: the catalog entry (`18331:10300`, `whisper_data:/config`,
  `WHISPER_MODEL=base-int8`, `WHISPER_BEAM=1`, `WHISPER_LANG=en`)

## Important correction

This LinuxServer image is a **Wyoming protocol** server for faster-whisper, not
an HTTP ASR webservice. Port 10300 is the Wyoming TCP port. There is no web UI
and `http://localhost:18331` does not respond to HTTP.

## Procedure

1. Pulled `lscr.io/linuxserver/faster-whisper:latest`
   (digest `sha256:2ecec643e57de34841da9681c5836f203d20884e3f1e03b73c4314716778fef5`)
   in 19 s.
2. Created volume `whisper_test_data` and started `faster-whisper` as
   `whisper-test` with `18331:10300`.
3. Waited for the first-start model download. The log reports LinuxServer
   `v3.12.0-ls23` and `wyoming-faster-whisper` `1.12.0`; the model directory
   `models--rhasspy--faster-whisper-base-int8` is about 80 MB in `/config`.
4. Opened a raw TCP connection to container port 10300 and sent
   `{"type":"describe"}\n`. The server returned a Wyoming `info` frame:

   ```json
   {"type":"info","version":"1.12.0","data_length":1259}
   {"asr":[{"name":"faster-whisper","installed":true,
     "description":"Faster Whisper transcription with CTranslate2",
     "models":[{"name":"base-int8","installed":true,
       "description":"base-int8","version":"1.2.1"}]}]}
   ```

   The container-side check `nc -z 127.0.0.1 10300` also succeeded.
5. Stopped and started the container. The 80 MB model remained in
   `whisper_data`, and the Wyoming `describe` response returned model
   `base-int8` again without a new download.

## Result

PASS for startup, port reachability, Wyoming protocol response, and model
persistence across restart.

Not verified: transcription. No audio sample was submitted and no transcript
was produced. The test deliberately did not download a larger model.

## Limitations

- CPU inference only in this test. The `:gpu` tag requires the NVIDIA
  container runtime, which the template does not request.
- The Wyoming port has no authentication. Keep it on a trusted network.
- Changing `WHISPER_MODEL` or `WHISPER_LANG` requires recreating the container.
- The service is intended for Home Assistant Assist or another Wyoming client,
  not for direct browser use.

## Browser note

No browser step exists for this template because port 10300 is not HTTP. The
in-app browser was disconnected during the session; it was not needed here.

## Cleanup

Removed container `whisper-test` and volume `whisper_test_data`. The pulled
image was kept for reuse.
