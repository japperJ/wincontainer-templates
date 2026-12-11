# WinContainers runtime test: Sunshine

- Template: `Sunshine` (`lizardbyte/sunshine:latest-ubuntu-24.04`)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2, build `10.0.26340`
- Browser: Chrome 158.0.8127.108, driven with Playwright in headless mode
- Image digest: `sha256:1e04dd6ee5f9a8ddcde53e4ebe4e5f40e465084f47898ecaed650d75685ebe36`
- Container: `sunshine-test` (`1944f856ffcc`), bridge network, `14790:47990/tcp`
- Volume: `sunshine_test_config` mounted at `/config`

## Tag note

The requested `lizardbyte/sunshine:latest` tag no longer exists. Pulling it
returned:

```
manifest for lizardbyte/sunshine:latest not found: manifest unknown
```

Upstream retired the bare `latest`, `master`, and `vX.X.X` tags in v0.18.0;
current tags combine version and OS. The template therefore uses
`lizardbyte/sunshine:latest-ubuntu-24.04`, which pulled successfully.

## Procedure

1. Pulled `lizardbyte/sunshine:latest-ubuntu-24.04`; WSLC logged the digest
   above.
2. Created volume `sunshine_test_config` with the Wincontainer MCP tools. No
   custom network was created; the container used the default bridge network.
3. Started `sunshine-test` with the template's environment and UI mapping:

   ```
   ports:   14790:47990
   env:     PUID=1000,PGID=1000,TZ=UTC
   volumes: sunshine_test_config:/config
   ```

4. Waited for startup. The log reached:

   ```
   Info: Configuration UI available at [https://localhost:47990]
   Info: Starting main loop
   ```

   The container stayed running, but it also logged that no capture method or
   encoder was available:

   ```
   Error: Couldn't load cuda: -1
   Warning: Couldn't find /dev/dri, kmsgrab won't be enabled
   Error: Neither WAYLAND_DISPLAY nor DISPLAY is set, so Sunshine is not running inside a graphical session.
   Fatal: Unable to find display or encoder during startup.
   Fatal: Please check that a display is connected and powered on.
   ```

5. Tried the requested `http://localhost:14790`. The server returned an empty
   reply because Sunshine's web UI speaks TLS on container port 47990. The same
   request over `https://localhost:14790` returned HTTP 307 to `/welcome`, then
   HTTP 200.

6. Loaded `https://localhost:14790/welcome` in Chrome with the self-signed
   certificate accepted. The page rendered the first-run form:

   ```
   Welcome to Sunshine!
   Before Getting Started, we need you to make a new username and password
   for accessing the Web UI.
   ```

   The page title was `Sunshine`, and the console had no errors or page
   exceptions. A screenshot of the welcome page and the authenticated page was
   captured during the test (not committed).

7. Created the web UI credentials in the form. The UI reported
   `Success! This page will reload soon`, and the Sunshine log recorded
   `New credentials have been created`.

8. Reloaded the UI with the new credentials. The server returned HTTP 200 and
   rendered the authenticated dashboard:

   ```
   Hello, Sunshine!
   Fatal: Unable to find display or encoder during startup.
   Fatal: Please check that a display is connected and powered on.
   ```

   The dashboard therefore loads, but it reports that streaming cannot start on
   this host because there is no GPU/display. There were no console errors.

9. Verified the state was written inside the volume:

   ```
   /config -> /home/lizard/.config/sunshine
   /config/sunshine_state.json
   /config/credentials/
   ```

10. Stopped and started `sunshine-test`. The new log did not repeat
    `sunshine_state.json doesn't exist`, and `https://localhost:14790` still
    accepted the same credentials and returned the authenticated
    `Hello, Sunshine!` dashboard. The configuration and credentials persisted.

## Result

PASS (web UI and persistence only) - the Sunshine web UI loaded first-run and
authenticated pages in Chrome with no console errors, accepted new credentials,
and retained them across a container restart.

Streaming and Moonlight pairing were **not tested**. No GPU or display is
exposed to the container, and no Moonlight client is available in this
environment. The web UI itself reports that display/encoder startup failed, so
this test does not claim that streaming works.

## Limitations

- The WSLC host has no `/dev/dri`, no CUDA device, and no `DISPLAY` or
  `WAYLAND_DISPLAY`; every encoder (NVENC, Vulkan, VAAPI, software) failed
  during startup.
- No Moonlight client is installed, so host discovery, PIN pairing, application
  launch, and video/audio streaming were not exercised.
- The test used bridge networking as required. Production streaming should use
  host networking, and the Moonlight client must reach the host over the LAN or
  a VPN. Windows/WSL GPU and display passthrough is not guaranteed.
- The UI is HTTPS-only in this image even though upstream's Docker README still
  shows `http://<host>:47990`. Browsers must accept the self-signed certificate.

## Cleanup

Removed container `sunshine-test` and volume `sunshine_test_config`. No network
was created. The pulled image was kept for reuse, and the temporary Chrome
profile and screenshots were removed from the test host. Existing containers,
volumes, and networks on the shared runtime were not touched.
