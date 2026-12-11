# WinContainers runtime test: Homepage

- Template: `Homepage` (`ghcr.io/gethomepage/homepage:latest`, v2.10.0)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2 (10.0.26340)
- Access under test: http://localhost:3010

## Procedure

1. Pulled `ghcr.io/gethomepage/homepage:latest`.
2. Created network `apps-dash-net` and volume `homepage_test_config`.
3. Started `homepage-test` on `apps-dash-net` with `3010:3000`,
   `homepage_test_config:/app/config`, and
   `HOMEPAGE_ALLOWED_HOSTS=localhost:3010`.
4. The first start without `HOMEPAGE_ALLOWED_HOSTS` returned HTTP 400
   ("Host validation failed"). After adding the variable, the page returned
   HTTP 200 with title `Homepage` and rendered the sample groups and widgets.
5. Opened the page in a real Chrome run (headless Chrome through Playwright;
   the in-app browser connection was unavailable in this session). The page
   rendered with no console errors and no failed requests. Screenshot captured.
6. Replaced `/app/config/services.yaml` with a minimal custom group and
   service, stopped and started the container, then reloaded the page. The
   custom `Persistence` group and `Probe` service were still present.
7. The container healthcheck reported `healthy`; no crash or restart loop.

## Result

PASS - the dashboard loads on http://localhost:3010 and configuration in
`homepage_config` survives a container restart. The template includes the
required `HOMEPAGE_ALLOWED_HOSTS` setting.

## Cleanup

Removed container `homepage-test`, volume `homepage_test_config`, and network
`apps-dash-net`. Browser process and temporary screenshots were removed after
the run. The pulled image was kept for reuse.
