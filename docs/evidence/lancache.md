# WinContainers runtime test: Lancache

- Template: `Lancache` (`lancachenet/monolithic:latest` and
  `lancachenet/lancache-dns:latest`)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2, build 10.0.26340
- Compose under test: the catalog entry with services `lancache` and `dns`,
  the `lancache_data:/data/cache` volume, and the published ports
  `18190:80/tcp`, `18443:443/tcp`, `15353:53/tcp`, `15353:53/udp`
- Test names: containers `lancache-test` and `lancache-dns-test`, network
  `lancache-test`, volume `lancache_test_data`

## Images

The issue named `ghcr.io/lancachenet/monolithic:latest` and
`ghcr.io/lancachenet/lancache-dns:latest`. Anonymous pulls from GHCR were
denied (`ghcr.io/token` returned `DENIED` and the manifest endpoint returned
`UNAUTHORIZED`), so the test used the project's official Docker Hub images:

| Image | Digest |
| --- | --- |
| `lancachenet/monolithic:latest` | `sha256:d51b8de81f4476d91554f975f1d4816b33c1510283c800131b3a2dd9fe0e1529` |
| `lancachenet/lancache-dns:latest` | `sha256:cdafae5ae148319976d5a883973603f6b3968c1ffc3d01322401e36a1bb37795` |

## Procedure

1. Pulled both images. The monolithic image is the current 2026-12-06 build;
   the DNS image is the 2026-12-01 build.
2. Created network `lancache-test`, volume `lancache_test_data`, and the two
   test containers. The cache was published on `18190:80/tcp` and
   `18443:443/tcp`; DNS was published on `15353:53/tcp` and `15353:53/udp`.
3. Started `lancache-test` with `CACHE_DOMAIN=lancache.local`,
   `CACHE_IP=host.docker.internal`, and `CACHE_DISK_SIZE=1000g`. The logs ended
   with `Config check successful`, `Starting Supervisord`, and `READY`, and the
   container's `/lancache-heartbeat` health check changed from `starting` to
   `healthy`.
4. Started `lancache-dns-test` with `DNS_BIND_IP=0.0.0.0`,
   `UPSTREAM_DNS=1.1.1.1`, `CACHE_DOMAIN=lancache.local`,
   `CACHE_IP=host.docker.internal`, `USE_GENERIC_CACHE=true`, and the test value
   `LANCACHE_IP=172.17.0.1`. The entrypoint cloned `uklans/cache-domains`,
   generated the RPZ/cache zones for every service (steam, epicgames, riot,
   blizzard, origin, uplay, wsus, xboxlive, and others), and ended with
   `Checking Bind9 config`, `Starting Supervisord`, and `READY`. The container
   health check passed.
5. Verified DNS on the published port. Windows `Resolve-DnsName` on this build
   does not expose a `-Port` parameter, and `nslookup -port=15353` did not get a
   response, so a small standard-library UDP/TCP DNS client was used against
   `127.0.0.1:15353`:

   ```text
   udp: name=steam.cache.lancache.net rcode=0 answers=1
     type=1 ttl=600 value=172.17.0.1
   tcp: name=steam.cache.lancache.net rcode=0 answers=1
     type=1 ttl=600 value=172.17.0.1
   ```

   `steam.cache.lancache.net` is intercepted and resolves to the configured
   cache IP. A control query for `example.com` returned the normal upstream A
   records (Cloudflare addresses), proving that non-cache queries are forwarded
   to `1.1.1.1`.

6. Verified the HTTP cache endpoint:

   ```powershell
   Invoke-WebRequest -Uri 'http://127.0.0.1:18190/' -UseBasicParsing
   ```

   returned HTTP 508. This is the cache's expected response for a request with
   no game-CDN host mapping; the access log records it as a `MISS`. The
   container's own health endpoint `http://127.0.0.1:18190/lancache-heartbeat`
   returned HTTP 204, and `curl -s http://127.0.0.1:8080/nginx_status` inside
   the container reported `Active connections: 1` with handled requests. TCP
   port 18443 (the HTTPS SNI proxy) accepted connections.

7. Wrote `/data/cache/persist-check.txt` inside the container, stopped and
   started `lancache-test`, and confirmed the file was still present. Stopped
   and started `lancache-dns-test`; after the restart the same UDP and TCP DNS
   queries returned the same intercepted address.
8. Removed containers `lancache-test` and `lancache-dns-test`, volume
   `lancache_test_data` plus the three anonymous volumes created by the
   monolithic image (`/data/cachedomains`, `/data/logs`, `/var/www`), and
   network `lancache-test`. Pulled images were kept for reuse.

## Result

PASS for startup, DNS interception/forwarding, HTTP endpoint liveness, and
service restarts. Both services reach `healthy`; the DNS server answers on both
UDP and TCP port 15353; cacheable host names resolve to the configured cache IP;
normal names are forwarded upstream; and the cache endpoint responds.

Limitations, stated explicitly:

- A full Steam/Epic download through the cache was not performed. That needs a
  real game client, a download of several GB, and a second download to measure
  the cache hit. This record does not claim a cache-hit speedup.
- The test used `LANCACHE_IP=172.17.0.1` (the Docker bridge IP) inside the
  isolated `lancache-test` network. A real LAN deployment must set
  `LANCACHE_IP` to the Windows host's LAN IPv4 address; the template's
  `192.168.1.10` is a placeholder.
- The template publishes `18190/18444` instead of `80/443` to avoid host-port
  collisions. Real game clients request ports 80/443, so a LAN deployment needs
  a port forward/NAT from 80/443 to 18190/18444, or a remap. DNS only supplies
  the IP address.
- Catalog remap: this test ran with HTTPS on host port 18443. During catalog
  integration 18443 collided with Nginx Proxy Manager, so the checked-in
  template uses 18444. The test steps below still refer to 18443.
- `CACHE_DOMAIN` and `CACHE_IP` are present as requested but are not read by the
  current images. The DNS image uses `USE_GENERIC_CACHE=true` and
  `LANCACHE_IP`, and its internal zone is `cache.lancache.net`.
- No router or DHCP change was made; the test queried the DNS port directly.
  Clients that keep a second DNS server can bypass the cache.
- The GHCR image names from the issue are not anonymously pullable. The
  official Docker Hub images were tested and are used by the template.
