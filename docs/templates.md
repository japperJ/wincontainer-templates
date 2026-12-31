# Container Templates

Generated from `templates.metadata.yaml` by `tools/validate_templates_metadata.py`.

Catalog entries: **138**

Unknown values are explicit. `partially_verified` means the record was derived from the catalog and checked for structural consistency, but the container was not started in a runtime.

Credentials shown here are local/demo values from the template. Change them before exposing a container beyond a trusted development machine.

## AI & Automation

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| n8n | `n8nio/n8n:latest` | http://localhost:5678 | partially_verified |
| n8n with PostgreSQL | `n8nio/n8n:latest` | http://localhost:18567 | partially_verified |
| Node-RED | `nodered/node-red:latest` | http://localhost:1880 | partially_verified |
| Open WebUI | `ghcr.io/open-webui/open-webui:main` | http://localhost:3000 | partially_verified |
| Ollama | `ollama/ollama:latest` | 11434->11434/tcp | partially_verified |
| Activepieces | `activepieces/activepieces:latest` | http://localhost:8080 | partially_verified |
| LM Studio | `lmstudio/server:latest` | 1234->1234/tcp | partially_verified |
| vLLM | `vllm/vllm-openai:latest` | http://localhost:8000 | partially_verified |
| Text Generation WebUI | `oobabooga/text-generation-webui:latest` | 7860->7860/tcp | partially_verified |
| ComfyUI | `ghcr.io/ai-dock/comfyui:latest-cpu` | http://localhost:18330 | verified |
| faster-whisper | `lscr.io/linuxserver/faster-whisper:latest` | 18331->10300/tcp | verified |
| LiteLLM | `ghcr.io/berriai/litellm:main-latest` | http://localhost:18332 | verified |
| Flowise | `flowiseai/flowise:latest` | http://localhost:18333 | verified |

## Analytics & Downloads

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Matomo | `matomo:latest` | http://localhost:8080 | partially_verified |
| qBittorrent | `lscr.io/linuxserver/qbittorrent:latest` | http://localhost:8080 | partially_verified |
| SABnzbd | `lscr.io/linuxserver/sabnzbd:latest` | http://localhost:8080 | partially_verified |
| Umami | `ghcr.io/umami-software/umami:latest` | http://localhost:3000 | partially_verified |
| Jackett | `lscr.io/linuxserver/jackett:latest` | 9117->9117/tcp | partially_verified |
| PostHog | `posthog/posthog:latest` | http://localhost:8000 | partially_verified |

## Communication & Notifications

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| ntfy | `binwiederhier/ntfy:latest` | http://localhost:8080 | partially_verified |
| Gotify | `gotify/server:latest` | http://localhost:8080 | partially_verified |
| Mattermost | `mattermost/mattermost-team-edition:latest` | 8065->8065/tcp | partially_verified |

## Databases & Messaging

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| PostgreSQL | `postgres:16` | 5432->5432/tcp | partially_verified |
| MySQL | `mysql:8` | 3306->3306/tcp | partially_verified |
| MariaDB | `mariadb:lts` | 3307->3306/tcp | partially_verified |
| Redis | `redis:latest` | 6379->6379/tcp | partially_verified |
| MongoDB | `mongo:7` | 27017->27017/tcp | partially_verified |
| Eclipse Mosquitto | `eclipse-mosquitto:2` | 1883->1883/tcp | partially_verified |
| RabbitMQ | `rabbitmq:4-management` | 5672->5672/tcp, 15672->15672/tcp | partially_verified |
| NocoDB | `nocodb/nocodb:latest` | http://localhost:8080 | partially_verified |
| InfluxDB | `influxdb:latest` | http://localhost:8086 | partially_verified |
| NATS | `nats:latest` | 4222->4222/tcp | partially_verified |
| Kafka | `bitnami/kafka:latest` | 9092->9092/tcp | partially_verified |

## Developer Tools

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Gitea | `gitea/gitea:latest` | http://localhost:3000 | partially_verified |
| Code-Server | `lscr.io/linuxserver/code-server:latest` | https://localhost:8443 | partially_verified |
| Forgejo | `codeberg.org/forgejo/forgejo:latest` | http://localhost:3000 | partially_verified |
| GitLab CE | `gitlab/gitlab-ce:latest` | http://localhost:8080, https://localhost:8443 | partially_verified |
| Node.js App | `node:latest` | http://localhost:8080 | partially_verified |
| FastAPI | `tiangolo/uvicorn-gunicorn-fastapi:latest` | http://localhost:8000 | partially_verified |
| ASP.NET | `mcr.microsoft.com/dotnet/aspnet:latest` | 5000->5000/tcp | partially_verified |
| Jenkins | `jenkins/jenkins:lts` | http://localhost:8082 | partially_verified |
| Gitea Actions Runner | `gitea/act_runner:latest` | unknown | partially_verified |

## Files & Backup

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Syncthing | `syncthing/syncthing:latest` | 8384->8384/tcp, 22000->22000/tcp | partially_verified |
| File Browser | `filebrowser/filebrowser:latest` | http://localhost:8080 | partially_verified |
| MinIO | `quay.io/minio/minio:latest` | http://localhost:9000 | partially_verified |
| Duplicati | `lscr.io/linuxserver/duplicati:latest` | http://localhost:8200 | partially_verified |
| SFTPGo | `drakkan/sftpgo:latest` | http://localhost:18250 | partially_verified |
| Kopia | `kopia/kopia:latest` | 51515->51515/tcp | partially_verified |
| Restic REST Server | `restic/rest-server:latest` | http://localhost:18251 | partially_verified |

## Games

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Minecraft Server | `itzg/minecraft-server:latest` | 25565->25565/tcp | partially_verified |
| Minecraft Bedrock | `itzg/minecraft-bedrock-server:latest` | 19132->19132/tcp, 19140-19155:19140-19155->?/udp | verified |
| Valheim | `lloesche/valheim-server:latest` | 2456->2456/udp, 2457->2457/udp | verified |
| Palworld | `thijsvanloef/palworld-server-docker:latest` | 8211->8211/udp, 27015->27015/udp | verified |
| Factorio | `factoriotools/factorio:latest` | 34197->34197/udp, 27016->27015/tcp | verified |
| Terraria | `ryshe/terraria:latest` | 17777->7777/tcp | verified |
| RomM | `rommapp/romm:latest` | http://localhost:18300 | verified |
| Sunshine | `lizardbyte/sunshine:latest-ubuntu-24.04` | 14790->47990/tcp, 47984-47989:47984-47989->?/tcp, 48010->48010/tcp, 47998-48000:47998-48000->?/udp | verified |
| Lancache | `lancachenet/monolithic:latest` | http://localhost:18190, https://localhost:18444 | verified |
| Red-DiscordBot | `phasecorex/red-discordbot:latest` | unknown | partially_verified |
| Counter-Strike 2 | `joedwards32/cs2:latest` | 27015->27015/tcp, 27015->27015/udp, 27020->27020/udp | partially_verified |
| 7 Days to Die | `vinanrra/7dtd-server:latest` | 26900->26900/tcp, 26900->26900/udp, 26901->26901/udp, 26902->26902/udp, 26903->26903/udp | verified |
| Project Zomboid | `zicstardust/project-zomboid-dedicated-server:latest` | 16261->16261/udp, 16262->16262/udp | verified |
| ARK: Survival Evolved | `hermsi/ark-server:latest` | 7777->7777/udp, 7778->7778/udp, 27015->27015/udp | verified |
| Rust | `didstopia/rust-server:latest` | 28015->28015/udp, 28016->28016/tcp | verified |

## Home & IoT

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Home Assistant | `ghcr.io/home-assistant/home-assistant:stable` | http://localhost:8123 | partially_verified |
| Homebridge | `homebridge/homebridge:latest` | http://localhost:8581 | partially_verified |
| Zigbee2MQTT | `koenkk/zigbee2mqtt:latest` | http://localhost:8080 | unknown |
| Grocy | `ghcr.io/grocy/grocy:latest` | http://localhost:9283 | partially_verified |
| Frigate | `ghcr.io/blakeblackshear/frigate:stable` | 5000->5000/tcp, 1935->1935/tcp | partially_verified |
| HomeBox | `ghcr.io/sysadminsmedia/homebox:latest` | http://localhost:7745 | partially_verified |

## Media & Photos

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Jellyfin | `jellyfin/jellyfin:latest` | http://localhost:8096 | partially_verified |
| Plex | `plexinc/pms-docker:latest` | http://localhost:32400 | partially_verified |
| Navidrome | `deluan/navidrome:latest` | http://localhost:4533 | partially_verified |
| PhotoPrism | `photoprism/photoprism:latest` | http://localhost:2342 | verified |
| Audiobookshelf | `ghcr.io/advplyr/audiobookshelf:latest` | http://localhost:8080 | partially_verified |
| Immich | `ghcr.io/immich-app/immich-server:release` | 2283->2283/tcp | partially_verified |
| Lidarr | `lscr.io/linuxserver/lidarr:latest` | 8686->8686/tcp | partially_verified |
| Bazarr | `lscr.io/linuxserver/bazarr:latest` | 6767->6767/tcp | partially_verified |
| Tautulli | `lscr.io/linuxserver/tautulli:latest` | http://localhost:18310 | verified |
| Komga | `gotson/komga:latest` | http://localhost:18311 | verified |

## Media Automation

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Sonarr | `lscr.io/linuxserver/sonarr:latest` | http://localhost:8989 | partially_verified |
| Radarr | `lscr.io/linuxserver/radarr:latest` | 7878->7878/tcp | partially_verified |
| Prowlarr | `lscr.io/linuxserver/prowlarr:latest` | http://localhost:9696 | partially_verified |
| Jellyseerr | `fallenbagel/jellyseerr:latest` | http://localhost:5055 | partially_verified |
| Tunarr | `ghcr.io/chrisbenincasa/tunarr:latest` | http://localhost:18320 | verified |
| Recyclarr | `ghcr.io/recyclarr/recyclarr:9` | unknown | verified |
| Maintainerr | `ghcr.io/jorenn92/maintainerr:latest` | http://localhost:18321 | verified |

## Monitoring & Management

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Portainer | `portainer/portainer-ce:latest` | http://localhost:9000 | partially_verified |
| Watchtower | `containrrr/watchtower:latest` | unknown | partially_verified |
| Dozzle | `amir20/dozzle:latest` | http://localhost:8081 | partially_verified |
| Homer | `b4bz/homer:latest` | http://localhost:8082 | partially_verified |
| Heimdall | `linuxserver/heimdall:latest` | http://localhost:8083 | partially_verified |
| Grafana | `grafana/grafana:latest` | http://localhost:3000 | partially_verified |
| Prometheus | `prom/prometheus:latest` | http://localhost:9090 | partially_verified |
| Uptime Kuma | `louislam/uptime-kuma:latest` | http://localhost:3001 | partially_verified |
| Netdata | `netdata/netdata:latest` | http://localhost:19999 | partially_verified |
| Changedetection.io | `ghcr.io/dgtlmoon/changedetection.io:latest` | 5000->5000/tcp | partially_verified |
| Homepage | `ghcr.io/gethomepage/homepage:latest` | http://localhost:3010 | verified |
| Beszel | `henrygd/beszel:latest` | http://localhost:8091 | verified |
| Scrutiny | `ghcr.io/analogj/scrutiny:master-omnibus` | http://localhost:8087 | partially_verified |
| Speedtest Tracker | `lscr.io/linuxserver/speedtest-tracker:latest` | http://localhost:8088 | verified |

## Networking & Security

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Pi-hole | `pihole/pihole:latest` | http://localhost:8085 | partially_verified |
| AdGuard Home | `adguard/adguardhome:latest` | http://localhost:8086 | partially_verified |
| Traefik | `traefik:latest` | http://localhost:80, http://localhost:8080, https://localhost:443 | partially_verified |
| Vault | `vault:latest` | http://localhost:8200 | partially_verified |
| Keycloak | `quay.io/keycloak/keycloak:latest` | http://localhost:8083 | partially_verified |
| Authentik | `ghcr.io/goauthentik/server:2026.11.0` | http://localhost:19000 | verified |
| Nginx Proxy Manager | `jc21/nginx-proxy-manager:latest` | http://localhost:18180, https://localhost:18443 | verified |

## Notes & Knowledge

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| BookStack | `lscr.io/linuxserver/bookstack:latest` | http://localhost:6875 | partially_verified |
| Memos | `ghcr.io/usememos/memos:stable` | http://localhost:5230 | partially_verified |
| Calibre-Web | `lscr.io/linuxserver/calibre-web:latest` | http://localhost:8083 | partially_verified |
| FreshRSS | `freshrss/freshrss:latest` | http://localhost:8080 | partially_verified |
| Joplin Server | `joplin/server:latest` | 22300->22300/tcp | partially_verified |
| Outline | `outlinewiki/outline:latest` | http://localhost:3000 | partially_verified |
| Miniflux | `miniflux/miniflux:latest` | http://localhost:18240 | verified |
| Linkwarden | `ghcr.io/linkwarden/linkwarden:latest` | http://localhost:18241 | verified |

## Productivity & Documents

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Nextcloud | `nextcloud:latest` | http://localhost:8080 | verified |
| Vaultwarden | `vaultwarden/server:latest` | http://localhost:8084 | partially_verified |
| Firefly III | `fireflyiii/core:latest` | http://localhost:8080 | partially_verified |
| Paperless-ngx | `ghcr.io/paperless-ngx/paperless-ngx:latest` | http://localhost:8000 | partially_verified |
| Stirling-PDF | `stirlingtools/stirling-pdf:latest` | http://localhost:8080 | partially_verified |
| Mealie | `ghcr.io/mealie-recipes/mealie:latest` | http://localhost:9000 | partially_verified |
| Vikunja | `vikunja/vikunja:latest` | http://localhost:3456 | partially_verified |
| SearXNG | `searxng/searxng:latest` | http://localhost:8080 | partially_verified |
| Wallabag | `wallabag/wallabag:latest` | http://localhost:8080 | partially_verified |
| Excalidraw | `excalidraw/excalidraw:latest` | http://localhost:18270 | verified |
| Grist | `gristlabs/grist:latest` | http://localhost:18271 | verified |
| Actual Budget | `actualbudget/actual-server:latest` | http://localhost:5006 | verified |

## Remote Access

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Headscale | `headscale/headscale:latest` | http://localhost:8080 | verified |
| RustDesk Server | `rustdesk/rustdesk-server:latest` | 21115->21115/tcp, 21116->21116/tcp, 21116->21116/udp, 21118->21118/tcp, 21117->21117/tcp, 21119->21119/tcp | partially_verified |
| wg-easy | `ghcr.io/wg-easy/wg-easy:latest` | 51821->51821/tcp, 51820->51820/udp | partially_verified |

## Web & CMS

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Nginx | `nginx:latest` | http://localhost:18080 | verified |
| Apache HTTP Server | `httpd:latest` | http://localhost:18081 | partially_verified |
| Caddy | `caddy:latest` | http://localhost:18082 | partially_verified |
| WordPress | `wordpress:latest` | http://localhost:8080 | partially_verified |
| Ghost | `ghost:5-alpine` | http://localhost:2368 | partially_verified |
| Shlink | `shlinkio/shlink:latest` | http://localhost:8080 | partially_verified |
| Strapi | `strapi/strapi:latest` | 1337->1337/tcp | partially_verified |

## Per-template notes

Each entry below preserves configured environment, credentials, volumes, setup notes, and documentation links from metadata.

### Nginx

High-performance static web server and reverse proxy

- Image: `nginx:latest`
- Platform: `linux/amd64`
- Container name: `nginx-web`
- Documentation: https://nginx.org
- Verification: `verified`; runtime test: `passed (app_version=WinContainers in-app session (Wincontainer MCP), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/nginx-port-remap.md)`
- Ports: 18080->80/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: unknown
- Setup notes:
  - First run serves the image default site at http://localhost:18080; no host content is mounted.
  - No login or credential is configured; application-specific access control is unknown.
  - Breaking change: host port 8080 moved to 18080 so Nginx no longer collides with the other web-server templates; update bookmarks and reverse-proxy targets.

### Apache HTTP Server

Popular open-source web server

- Image: `httpd:latest`
- Platform: `linux/amd64`
- Container name: `apache-web`
- Documentation: https://httpd.apache.org
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 18081->80/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: unknown
- Setup notes:
  - First run serves the image default site at http://localhost:18081; no host content is mounted.
  - No login or credential is configured; application-specific access control is unknown.
  - Breaking change: host port 8080 moved to 18081 so Apache no longer collides with the other web-server templates; update bookmarks and reverse-proxy targets.

### Caddy

Automatic HTTPS web server

- Image: `caddy:latest`
- Platform: `linux/amd64`
- Container name: `caddy-web`
- Documentation: https://caddyserver.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 18082->80/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `./Caddyfile->/etc/caddy/Caddyfile`
- Setup notes:
  - Create ./Caddyfile before starting; the host file is mounted at /etc/caddy/Caddyfile.
  - Host port 18082 is reserved for Caddy; change the mapping if it is occupied. HTTPS and certificates are unknown until the Caddyfile is supplied.
  - Breaking change: host port 8080 moved to 18082 so Caddy no longer collides with the other web-server templates; update bookmarks and reverse-proxy targets.

### PostgreSQL

Advanced open-source relational database

- Image: `postgres:16`
- Platform: `linux/amd64`
- Container name: `postgres`
- Documentation: https://postgresql.org
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 5432->5432/tcp
- Connect: none
- Requirements: none
- Environment: `POSTGRES_PASSWORD=postgres` (db)
- Credentials: `POSTGRES_PASSWORD=postgres` (configured; insecure demo default)
- Volumes: `pg_data->/var/lib/postgresql/data`
- Setup notes:
  - The container initializes a PostgreSQL cluster in the pg_data volume on first run.
  - Connect on host port 5432; the configured password is postgres and is a demo value. Database name and user are not configured here, so their defaults are unknown.
  - db.POSTGRES_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### MySQL

Popular open-source relational database

- Image: `mysql:8`
- Platform: `linux/amd64`
- Container name: `mysql`
- Documentation: https://mysql.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 3306->3306/tcp
- Connect: none
- Requirements: none
- Environment: `MYSQL_ROOT_PASSWORD=root` (db), `MYSQL_DATABASE=app` (db)
- Credentials: `MYSQL_ROOT_PASSWORD=root` (configured; insecure demo default)
- Volumes: `mysql_data->/var/lib/mysql`
- Setup notes:
  - The container initializes database app in the mysql_data volume on first run.
  - Root password is root and is a demo value; host port 3306 is exposed. No application user is configured.
  - db.MYSQL_ROOT_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### MariaDB

Community-developed MySQL-compatible database

- Image: `mariadb:lts`
- Platform: `linux/amd64`
- Container name: `mariadb`
- Documentation: https://mariadb.org
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 3307->3306/tcp
- Connect: none
- Requirements: none
- Environment: `MYSQL_ROOT_PASSWORD=root` (db), `MYSQL_DATABASE=app` (db)
- Credentials: `MYSQL_ROOT_PASSWORD=root` (configured; insecure demo default)
- Volumes: `mariadb_data->/var/lib/mysql`
- Setup notes:
  - The container initializes database app in the mariadb_data volume on first run.
  - Root password is root and is a demo value; host port 3307 maps to container port 3306. No application user is configured.
  - db.MYSQL_ROOT_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Redis

In-memory data structure store, cache, and message broker

- Image: `redis:latest`
- Platform: `linux/amd64`
- Container name: `redis`
- Documentation: https://redis.io
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 6379->6379/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: unknown
- Setup notes:
  - Redis starts without a configured password or persistent volume; data is not declared durable by this Compose record.
  - Connect on host port 6379. Authentication and a production persistence policy are unknown.

### MongoDB

Document-oriented NoSQL database

- Image: `mongo:7`
- Platform: `linux/amd64`
- Container name: `mongo`
- Documentation: https://mongodb.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 27017->27017/tcp
- Connect: none
- Requirements: none
- Environment: `MONGO_INITDB_ROOT_USERNAME=admin` (db), `MONGO_INITDB_ROOT_PASSWORD=password` (db)
- Credentials: `MONGO_INITDB_ROOT_USERNAME=admin` (configured; insecure demo default), `MONGO_INITDB_ROOT_PASSWORD=password` (configured; insecure demo default)
- Volumes: `mongo_data->/data/db`
- Setup notes:
  - The container initializes the admin user in the mongo_data volume on first run.
  - Use admin/password from the Compose record on host port 27017; both are demo credentials.
  - db.MONGO_INITDB_ROOT_USERNAME is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MONGO_INITDB_ROOT_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Portainer

Lightweight container management UI

- Image: `portainer/portainer-ce:latest`
- Platform: `linux/amd64`
- Container name: `portainer`
- Documentation: https://portainer.io
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 9000->9000/tcp
- Connect: none
- Requirements: docker_socket
- Environment: unknown
- Credentials: unknown
- Volumes: `/var/run/docker.sock->/var/run/docker.sock`
- Setup notes:
  - First run opens the Portainer UI on http://localhost:9000 and requires creating the initial administrator account; credentials are not preconfigured.
  - The Docker socket is mounted read/write, granting control over the host Docker engine; review this before use.
  - portainer mounts a host path (/var/run/docker.sock); review host-data and privilege exposure before use.

### Watchtower

Automatically update running containers

- Image: `containrrr/watchtower:latest`
- Platform: `linux/amd64`
- Container name: `watchtower`
- Documentation: https://containrrr.dev/watchtower
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: unknown
- Connect: none
- Requirements: docker_socket
- Environment: unknown
- Credentials: unknown
- Volumes: `/var/run/docker.sock->/var/run/docker.sock`
- Setup notes:
  - This template has no published UI or port and watches the Docker engine through the mounted socket.
  - The Docker socket is mounted read/write; update scope, schedules, and registry credentials are not configured and are unknown.
  - watchtower mounts a host path (/var/run/docker.sock); review host-data and privilege exposure before use.

### Dozzle

Realtime log viewer for containers

- Image: `amir20/dozzle:latest`
- Platform: `linux/amd64`
- Container name: `dozzle`
- Documentation: https://dozzle.dev
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8081->8080/tcp
- Connect: none
- Requirements: docker_socket
- Environment: unknown
- Credentials: unknown
- Volumes: `/var/run/docker.sock->/var/run/docker.sock`
- Setup notes:
  - Open the log viewer at http://localhost:8081; no application login is configured in Compose.
  - The Docker socket is mounted read/write so container logs are exposed; review host access before use.
  - dozzle mounts a host path (/var/run/docker.sock); review host-data and privilege exposure before use.

### Home Assistant

Open-source home automation platform

- Image: `ghcr.io/home-assistant/home-assistant:stable`
- Platform: `linux/amd64`
- Container name: `homeassistant`
- Documentation: https://home-assistant.io
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8123->8123/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `./config->/config`
- Setup notes:
  - Create or allow ./config to be used as /config; first run creates the Home Assistant onboarding state there.
  - Complete onboarding in the UI at http://localhost:8123. No credentials are preconfigured; the host network/discovery requirements are unknown.

### n8n

Workflow automation with visual editor

- Image: `n8nio/n8n:latest`
- Platform: `linux/amd64`
- Container name: `n8n`
- Documentation: https://n8n.io
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 5678->5678/tcp
- Connect: none
- Requirements: none
- Environment: `N8N_HOST=localhost` (n8n), `N8N_PORT=5678` (n8n)
- Credentials: unknown
- Volumes: `n8n_data->/home/node/.n8n`
- Setup notes:
  - Open http://localhost:5678; n8n uses its built-in SQLite database at ~/.n8n/database.sqlite, stored in the n8n_data volume. No separate database container is used.
  - Complete n8n's first-run owner account setup in the UI. Keep the n8n_data volume: it stores the instance configuration and encryption key.
  - Current n8n supports SQLite and PostgreSQL. MySQL/MariaDB support was deprecated from n8n 1.0; PostgreSQL-compatible derivatives such as AlloyDB, CockroachDB, and YugabyteDB are unsupported. See https://docs.n8n.io/deploy/host-n8n/configure-n8n/choose-n8ns-database/.

### n8n with PostgreSQL

Workflow automation with PostgreSQL 18 storage

- Image: `n8nio/n8n:latest`
- Variant of: `n8n`
- Platform: `linux/amd64`
- Container name: `n8n-postgres`
- Documentation: https://docs.n8n.io/deploy/host-n8n/install-options/install-using-docker-compose/
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 18567->5678/tcp
- Connect: none
- Requirements: none
- Environment: `POSTGRES_DB=n8n` (postgres), `POSTGRES_USER=n8n` (postgres), `POSTGRES_PASSWORD=n8n-demo-password` (postgres), `PGDATA=/var/lib/postgresql/data` (postgres), `DB_TYPE=postgresdb` (n8n), `DB_POSTGRESDB_DATABASE=n8n` (n8n), `DB_POSTGRESDB_HOST=postgres` (n8n), `DB_POSTGRESDB_PORT=5432` (n8n), `DB_POSTGRESDB_USER=n8n` (n8n), `DB_POSTGRESDB_PASSWORD=n8n-demo-password` (n8n), `DB_POSTGRESDB_SCHEMA=public` (n8n), `N8N_HOST=localhost` (n8n), `N8N_PORT=5678` (n8n), `N8N_EDITOR_BASE_URL=http://localhost:18567/` (n8n), `N8N_WEBHOOK_URL=http://localhost:18567/` (n8n)
- Credentials: `POSTGRES_USER=n8n` (configured; insecure demo default), `POSTGRES_PASSWORD=n8n-demo-password` (configured; insecure demo default), `DB_POSTGRESDB_USER=n8n` (configured; insecure demo default), `DB_POSTGRESDB_PASSWORD=n8n-demo-password` (configured; insecure demo default)
- Volumes: `n8n_postgres_data->/var/lib/postgresql/data`, `n8n_postgres_config->/home/node/.n8n`
- Setup notes:
  - Open http://localhost:18567. The PostgreSQL service has no published host port; n8n reaches it on the private Compose network.
  - PostgreSQL 18 stores its data in the n8n_postgres_data volume at /var/lib/postgresql/data. PGDATA is set to that path, and n8n waits for the database healthcheck before it starts.
  - POSTGRES_PASSWORD and DB_POSTGRESDB_PASSWORD use the same demo value. Change both before exposing the stack; complete n8n's first-run owner account setup in the UI.
  - Keep both n8n_postgres_config and n8n_postgres_data volumes. The n8n volume stores its encryption key and other instance data. Change N8N_EDITOR_BASE_URL and N8N_WEBHOOK_URL if the public URL is not http://localhost:18567/.
  - Current n8n supports SQLite and PostgreSQL. MySQL/MariaDB support was deprecated from n8n 1.0; PostgreSQL-compatible derivatives such as AlloyDB, CockroachDB, and YugabyteDB are unsupported. See https://docs.n8n.io/deploy/host-n8n/configure-n8n/choose-n8ns-database/ and https://docs.n8n.io/deploy/host-n8n/configure-n8n/basic-configuration/use-environment-variables/database/.
  - postgres.POSTGRES_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - postgres.POSTGRES_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - n8n.DB_POSTGRESDB_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - n8n.DB_POSTGRESDB_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Node-RED

Low-code programming for event-driven applications

- Image: `nodered/node-red:latest`
- Platform: `linux/amd64`
- Container name: `nodered`
- Documentation: https://nodered.org
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 1880->1880/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `nodered_data->/data`
- Setup notes:
  - Open http://localhost:1880; flows and settings persist in the nodered_data volume.
  - No admin authentication is configured in Compose; secure the editor before exposing it.

### Homer

Simple static homepage for your server

- Image: `b4bz/homer:latest`
- Platform: `linux/amd64`
- Container name: `homer`
- Documentation: https://github.com/bastienwirtz/homer
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8082->8080/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `./config->/www/assets`
- Setup notes:
  - Provide the Homer configuration under ./config, mounted as /www/assets; the directory must contain the expected site assets for a useful first run.
  - Open http://localhost:8082. No login is configured; host port 8082 may be occupied by another template.

### Heimdall

Application dashboard for your homelab

- Image: `linuxserver/heimdall:latest`
- Platform: `linux/amd64`
- Container name: `heimdall`
- Documentation: https://heimdall.site
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8083->80/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `heimdall_config->/config`
- Setup notes:
  - Open http://localhost:8083 and complete the application setup in the persistent heimdall_config volume.
  - No credentials are configured in Compose; first-run login behavior is image-dependent and unknown.

### Jellyfin

Free media server for streaming

- Image: `jellyfin/jellyfin:latest`
- Platform: `linux/amd64`
- Container name: `jellyfin`
- Documentation: https://jellyfin.org
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8096->8096/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `jellyfin_config->/config`, `/path/to/media->/media`
- Setup notes:
  - Replace /path/to/media with the host media directory before starting; it is mounted at /media.
  - Open http://localhost:8096 and complete the first-run server wizard. No credentials are preconfigured; media permissions are host-dependent.
  - jellyfin mounts a host path (/path/to/media); review host-data and privilege exposure before use.

### Plex

Stream your media collection anywhere

- Image: `plexinc/pms-docker:latest`
- Platform: `linux/amd64`
- Container name: `plex`
- Documentation: https://plex.tv
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 32400->32400/tcp
- Connect: none
- Requirements: none
- Environment: `TZ=UTC` (plex)
- Credentials: unknown
- Volumes: `plex_config->/config`, `/path/to/media->/data`
- Setup notes:
  - Replace /path/to/media with the host media directory before starting; it is mounted at /data.
  - Open http://localhost:32400. The Compose record sets TZ=UTC but provides no claim token or login; Plex account/setup requirements are unknown here.
  - plex mounts a host path (/path/to/media); review host-data and privilege exposure before use.

### Grafana

Analytics and monitoring dashboards

- Image: `grafana/grafana:latest`
- Platform: `linux/amd64`
- Container name: `grafana`
- Documentation: https://grafana.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 3000->3000/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `grafana_data->/var/lib/grafana`
- Setup notes:
  - Open http://localhost:3000 and complete or confirm the first-run administrator setup; Grafana data persists in grafana_data.
  - No credentials are configured in Compose, so the initial login is image-default/unknown rather than a catalog-provided value.

### Prometheus

Metrics collection and alerting toolkit

- Image: `prom/prometheus:latest`
- Platform: `linux/amd64`
- Container name: `prometheus`
- Documentation: https://prometheus.io
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 9090->9090/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `./prometheus.yml->/etc/prometheus/prometheus.yml`
- Setup notes:
  - Create ./prometheus.yml before starting; it is mounted as /etc/prometheus/prometheus.yml and is required for the intended scrape configuration.
  - Open http://localhost:9090. No authentication is configured; host port 9090 is a direct monitoring endpoint.

### Uptime Kuma

Self-hosted uptime monitoring

- Image: `louislam/uptime-kuma:latest`
- Platform: `linux/amd64`
- Container name: `uptime-kuma`
- Documentation: https://github.com/louislam/uptime-kuma
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 3001->3001/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `uptime_kuma_data->/app/data`
- Setup notes:
  - Open http://localhost:3001 and create the first administrator account; data persists in uptime_kuma_data.
  - No credentials are preconfigured. Host port 3001 may conflict with another local service.

### Nextcloud

Self-hosted file sync and share platform

- Image: `nextcloud:latest`
- Platform: `linux/amd64`
- Container name: `nextcloud`
- Documentation: https://nextcloud.com
- Verification: `verified`; runtime test: `passed (app_version=WinContainers in-app session (Wincontainer MCP), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/nextcloud.md)`
- Ports: 8080->80/tcp
- Connect: none
- Requirements: none
- Environment: `MYSQL_HOST=db` (nextcloud), `MYSQL_DATABASE=nextcloud` (nextcloud), `MYSQL_USER=nextcloud` (nextcloud), `MYSQL_PASSWORD=nextcloud` (nextcloud), `MARIADB_ROOT_PASSWORD=nextcloud` (db), `MARIADB_DATABASE=nextcloud` (db), `MARIADB_USER=nextcloud` (db), `MARIADB_PASSWORD=nextcloud` (db)
- Credentials: `MYSQL_USER=nextcloud` (configured; insecure demo default), `MYSQL_PASSWORD=nextcloud` (configured; insecure demo default), `MARIADB_ROOT_PASSWORD=nextcloud` (configured; insecure demo default), `MARIADB_USER=nextcloud` (configured; insecure demo default), `MARIADB_PASSWORD=nextcloud` (configured; insecure demo default)
- Volumes: `nextcloud_data->/var/www/html`, `nextcloud_db->/var/lib/mysql`
- Setup notes:
  - The bundled MariaDB service initializes database nextcloud, and the app waits for its healthcheck before starting.
  - Open http://localhost:8080 and complete the Nextcloud installer. Database user/password are demo values; change them before exposing the service.
  - nextcloud.MYSQL_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - nextcloud.MYSQL_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MARIADB_ROOT_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MARIADB_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MARIADB_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Vaultwarden

Lightweight Bitwarden-compatible password manager

- Image: `vaultwarden/server:latest`
- Platform: `linux/amd64`
- Container name: `vaultwarden`
- Documentation: https://github.com/dani-garcia/vaultwarden
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8084->80/tcp
- Connect: none
- Requirements: none
- Environment: `SIGNUPS_ALLOWED=true` (vaultwarden)
- Credentials: unknown
- Volumes: `vaultwarden_data->/data`
- Setup notes:
  - Open http://localhost:8084; data persists in vaultwarden_data.
  - SIGNUPS_ALLOWED=true enables open account registration in this template. No admin token or initial login is configured; change this before exposing the service.

### Pi-hole

Network-wide ad blocking and DNS sinkhole

- Image: `pihole/pihole:latest`
- Platform: `linux/amd64`
- Container name: `pihole`
- Documentation: https://pi-hole.net
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 53->53/tcp, 53->53/udp, 8085->80/tcp
- Connect: localhost:53 (udp, 53)
- Requirements: none
- Environment: `TZ=UTC` (pihole), `WEBPASSWORD=admin` (pihole)
- Credentials: `WEBPASSWORD=admin` (configured; insecure demo default)
- Volumes: `pihole_config->/etc/pihole`
- Setup notes:
  - First run exposes the web UI at http://localhost:8085 and stores configuration in pihole_config.
  - WEBPASSWORD=admin is a demo credential. Host ports 53/tcp and 53/udp must be free and can conflict with the host DNS service or AdGuard Home.
  - pihole.WEBPASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### AdGuard Home

Network-wide ad and tracker blocking DNS server

- Image: `adguard/adguardhome:latest`
- Platform: `linux/amd64`
- Container name: `adguard`
- Documentation: https://adguard.com/adguard-home
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 53->53/tcp, 53->53/udp, 8086->80/tcp
- Connect: localhost:53 (udp, 53)
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `adguard_data->/opt/adguardhome/work`
- Setup notes:
  - Known first-run step: open http://localhost:8086 and complete the setup wizard; no configuration file or credentials are supplied.
  - Host ports 53/tcp and 53/udp must be free. The initial wizard may change the UI/DNS bindings; exact post-setup ports and login are unknown.

### Gitea

Lightweight self-hosted Git service

- Image: `gitea/gitea:latest`
- Platform: `linux/amd64`
- Container name: `gitea`
- Documentation: https://about.gitea.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 3000->3000/tcp, 2222->22/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `gitea_data->/data`, `/etc/timezone->/etc/timezone`, `/etc/localtime->/etc/localtime`
- Setup notes:
  - Open http://localhost:3000 and complete the initial setup; repository data persists in gitea_data.
  - SSH is exposed on host port 2222 to container port 22. Host timezone files are required on Unix-like hosts; login/database settings are not configured.
  - server mounts a host path (/etc/timezone); review host-data and privilege exposure before use.
  - server mounts a host path (/etc/localtime); review host-data and privilege exposure before use.

### WordPress

Open-source CMS and blogging platform

- Image: `wordpress:latest`
- Platform: `linux/amd64`
- Container name: `wordpress`
- Documentation: https://wordpress.org
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8080->80/tcp
- Connect: none
- Requirements: none
- Environment: `WORDPRESS_DB_HOST=db` (wordpress), `WORDPRESS_DB_USER=wordpress` (wordpress), `WORDPRESS_DB_PASSWORD=wordpress` (wordpress), `WORDPRESS_DB_NAME=wordpress` (wordpress), `MYSQL_DATABASE=wordpress` (db), `MYSQL_USER=wordpress` (db), `MYSQL_PASSWORD=wordpress` (db), `MYSQL_RANDOM_ROOT_PASSWORD=1` (db)
- Credentials: `WORDPRESS_DB_USER=wordpress` (configured; insecure demo default), `WORDPRESS_DB_PASSWORD=wordpress` (configured; insecure demo default), `MYSQL_USER=wordpress` (configured; insecure demo default), `MYSQL_PASSWORD=wordpress` (configured; insecure demo default), `MYSQL_RANDOM_ROOT_PASSWORD=1` (configured; insecure demo default)
- Volumes: `wordpress_data->/var/www/html`, `wp_db->/var/lib/mysql`
- Setup notes:
  - The bundled MySQL service initializes alongside WordPress; allow database startup before completing the installer at http://localhost:8080.
  - wordpress/wordpress database credentials are demo values. Host port 8080 is shared by multiple templates; change it if occupied.
  - wordpress.WORDPRESS_DB_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - wordpress.WORDPRESS_DB_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MYSQL_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MYSQL_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MYSQL_RANDOM_ROOT_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Ghost

Modern publishing platform for newsletters and content

- Image: `ghost:5-alpine`
- Platform: `linux/amd64`
- Container name: `ghost`
- Documentation: https://ghost.org
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 2368->2368/tcp
- Connect: none
- Requirements: none
- Environment: `database__client=mysql` (ghost), `database__connection__host=db` (ghost), `database__connection__user=root` (ghost), `database__connection__password=example` (ghost), `database__connection__database=ghost` (ghost), `url=http://localhost:2368` (ghost), `MYSQL_ROOT_PASSWORD=example` (db)
- Credentials: `database__connection__user=root` (configured; insecure demo default), `database__connection__password=example` (configured; insecure demo default), `MYSQL_ROOT_PASSWORD=example` (configured; insecure demo default)
- Volumes: `ghost_data->/var/lib/ghost/content`, `ghost_db->/var/lib/mysql`
- Setup notes:
  - The bundled MySQL service is configured with database ghost and root password example; allow it to initialize before opening http://localhost:2368.
  - The Ghost database credentials and URL are demo/local values. Production mail, HTTPS, and admin setup are not configured.
  - ghost.database__connection__user is a literal demo credential from templates.yaml; replace it before non-demo use.
  - ghost.database__connection__password is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MYSQL_ROOT_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Matomo

Privacy-friendly web analytics platform

- Image: `matomo:latest`
- Platform: `linux/amd64`
- Container name: `matomo`
- Documentation: https://matomo.org
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8080->80/tcp
- Connect: none
- Requirements: none
- Environment: `MATOMO_DATABASE_HOST=db` (matomo), `MATOMO_DATABASE_ADAPTER=pdo_mysql` (matomo), `MATOMO_DATABASE_TABLES_PREFIX=matomo_` (matomo), `MATOMO_DATABASE_USERNAME=matomo` (matomo), `MATOMO_DATABASE_PASSWORD=matomo` (matomo), `MATOMO_DATABASE_DBNAME=matomo` (matomo), `MYSQL_DATABASE=matomo` (db), `MYSQL_USER=matomo` (db), `MYSQL_PASSWORD=matomo` (db), `MYSQL_ROOT_PASSWORD=root` (db)
- Credentials: `MATOMO_DATABASE_USERNAME=matomo` (configured; insecure demo default), `MATOMO_DATABASE_PASSWORD=matomo` (configured; insecure demo default), `MYSQL_USER=matomo` (configured; insecure demo default), `MYSQL_PASSWORD=matomo` (configured; insecure demo default), `MYSQL_ROOT_PASSWORD=root` (configured; insecure demo default)
- Volumes: `matomo_data->/var/www/html`, `matomo_db->/var/lib/mysql`
- Setup notes:
  - The bundled MySQL service initializes database matomo; complete the Matomo installer at http://localhost:8080 after the database is ready.
  - Matomo database credentials are demo values. Host port 8080 is shared by multiple templates and may need remapping.
  - matomo.MATOMO_DATABASE_USERNAME is a literal demo credential from templates.yaml; replace it before non-demo use.
  - matomo.MATOMO_DATABASE_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MYSQL_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MYSQL_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MYSQL_ROOT_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Firefly III

Self-hosted personal finance manager

- Image: `fireflyiii/core:latest`
- Platform: `linux/amd64`
- Container name: `firefly`
- Documentation: https://firefly-iii.org
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8080->8080/tcp
- Connect: none
- Requirements: none
- Environment: `APP_ENV=production` (firefly), `APP_DEBUG=false` (firefly), `APP_KEY=SomeRandomStringOf32CharsExactly` (firefly), `APP_URL=http://localhost:8080` (firefly), `DB_CONNECTION=pgsql` (firefly), `DB_HOST=db` (firefly), `DB_PORT=5432` (firefly), `DB_DATABASE=firefly` (firefly), `DB_USERNAME=firefly` (firefly), `DB_PASSWORD=firefly_pass` (firefly), `POSTGRES_DB=firefly` (db), `POSTGRES_USER=firefly` (db), `POSTGRES_PASSWORD=firefly_pass` (db)
- Credentials: `APP_KEY=SomeRandomStringOf32CharsExactly` (configured; insecure demo default), `DB_USERNAME=firefly` (configured; insecure demo default), `DB_PASSWORD=firefly_pass` (configured; insecure demo default), `POSTGRES_USER=firefly` (configured; insecure demo default), `POSTGRES_PASSWORD=firefly_pass` (configured; insecure demo default)
- Volumes: `firefly_upload->/var/www/html/storage/upload`, `firefly_db->/var/lib/postgresql/data`
- Setup notes:
  - The bundled PostgreSQL service initializes database firefly; the application may need the database to be ready before first access at http://localhost:8080.
  - APP_KEY and database credentials are literal demo values. Replace them before use; host port 8080 is commonly occupied.
  - firefly.APP_KEY is a literal demo credential from templates.yaml; replace it before non-demo use.
  - firefly.DB_USERNAME is a literal demo credential from templates.yaml; replace it before non-demo use.
  - firefly.DB_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Code-Server

VS Code in the browser

- Image: `lscr.io/linuxserver/code-server:latest`
- Platform: `linux/amd64`
- Container name: `code-server`
- Documentation: https://coder.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8443->8443/tcp
- Connect: none
- Requirements: none
- Environment: `PUID=1000` (code-server), `PGID=1000` (code-server), `TZ=UTC` (code-server), `PASSWORD=password` (code-server), `SUDO_PASSWORD=password` (code-server), `DEFAULT_WORKSPACE=/config/workspace` (code-server)
- Credentials: `PASSWORD=password` (configured; insecure demo default), `SUDO_PASSWORD=password` (configured; insecure demo default)
- Volumes: `code_server_config->/config`
- Setup notes:
  - Open http://localhost:8443; the workspace persists under code_server_config/config/workspace.
  - PASSWORD and SUDO_PASSWORD are both password and are demo credentials. PUID/PGID are set to 1000; adjust for host filesystem ownership if needed.
  - code-server.PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - code-server.SUDO_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Sonarr

TV show download automation and library manager

- Image: `lscr.io/linuxserver/sonarr:latest`
- Platform: `linux/amd64`
- Container name: `sonarr`
- Documentation: https://sonarr.tv
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8989->8989/tcp
- Connect: none
- Requirements: none
- Environment: `PUID=1000` (sonarr), `PGID=1000` (sonarr), `TZ=UTC` (sonarr)
- Credentials: unknown
- Volumes: `sonarr_config->/config`, `/path/to/data->/data`
- Setup notes:
  - Replace /path/to/data with the host media/download tree before starting; it is mounted at /data.
  - Open http://localhost:8989 and complete application setup. No login is configured in Compose; PUID/PGID are 1000.
  - sonarr mounts a host path (/path/to/data); review host-data and privilege exposure before use.

### Radarr

Movie download automation and library manager

- Image: `lscr.io/linuxserver/radarr:latest`
- Platform: `linux/amd64`
- Container name: `radarr`
- Documentation: https://radarr.video
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 7878->7878/tcp
- Connect: none
- Requirements: none
- Environment: `PUID=1000` (radarr), `PGID=1000` (radarr), `TZ=UTC` (radarr)
- Credentials: unknown
- Volumes: `radarr_config->/config`, `/path/to/data->/data`
- Setup notes:
  - Replace /path/to/data with the host media/download tree before starting; it is mounted at /data.
  - Open http://localhost:7878 and complete application setup. No login is configured in Compose; PUID/PGID are 1000.
  - radarr mounts a host path (/path/to/data); review host-data and privilege exposure before use.

### Prowlarr

Centralized indexer manager for media automation

- Image: `lscr.io/linuxserver/prowlarr:latest`
- Platform: `linux/amd64`
- Container name: `prowlarr`
- Documentation: https://prowlarr.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 9696->9696/tcp
- Connect: none
- Requirements: none
- Environment: `PUID=1000` (prowlarr), `PGID=1000` (prowlarr), `TZ=UTC` (prowlarr)
- Credentials: unknown
- Volumes: `prowlarr_config->/config`
- Setup notes:
  - Open http://localhost:9696 and add indexers and application connections during first-run setup.
  - No credentials or external download services are configured; PUID/PGID are 1000 and the required downstream services are unknown.

### Navidrome

Open-source music server and streamer

- Image: `deluan/navidrome:latest`
- Platform: `linux/amd64`
- Container name: `navidrome`
- Documentation: https://navidrome.org
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 4533->4533/tcp
- Connect: none
- Requirements: none
- Environment: `ND_SCANSCHEDULE=1h` (navidrome), `ND_LOGLEVEL=info` (navidrome)
- Credentials: unknown
- Volumes: `navidrome_data->/data`, `/path/to/music->/music`
- Setup notes:
  - Replace /path/to/music with the host music directory before starting; it is mounted read/write at /music.
  - Open http://localhost:4533 and create the first account. ND_SCANSCHEDULE is 1h; host file permissions may require matching UID/GID configuration.
  - navidrome mounts a host path (/path/to/music); review host-data and privilege exposure before use.

### PhotoPrism

AI-powered photo management application

- Image: `photoprism/photoprism:latest`
- Platform: `linux/amd64`
- Container name: `photoprism`
- Documentation: https://photoprism.app
- Verification: `verified`; runtime test: `passed (app_version=WinContainers in-app session (Wincontainer MCP), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/photoprism.md)`
- Ports: 2342->2342/tcp
- Connect: none
- Requirements: none
- Environment: `PHOTOPRISM_ADMIN_PASSWORD=admin` (photoprism), `PHOTOPRISM_DATABASE_DRIVER=mysql` (photoprism), `PHOTOPRISM_DATABASE_SERVER=db:3306` (photoprism), `PHOTOPRISM_DATABASE_NAME=photoprism` (photoprism), `PHOTOPRISM_DATABASE_USER=photoprism` (photoprism), `PHOTOPRISM_DATABASE_PASSWORD=photoprism` (photoprism), `MYSQL_ROOT_PASSWORD=root` (db), `MYSQL_DATABASE=photoprism` (db), `MYSQL_USER=photoprism` (db), `MYSQL_PASSWORD=photoprism` (db)
- Credentials: `PHOTOPRISM_ADMIN_PASSWORD=admin` (configured; insecure demo default), `PHOTOPRISM_DATABASE_USER=photoprism` (configured; insecure demo default), `PHOTOPRISM_DATABASE_PASSWORD=photoprism` (configured; insecure demo default), `MYSQL_ROOT_PASSWORD=root` (configured; insecure demo default), `MYSQL_USER=photoprism` (configured; insecure demo default), `MYSQL_PASSWORD=photoprism` (configured; insecure demo default)
- Volumes: `photoprism_data->/photoprism/storage`, `/path/to/photos->/photoprism/originals`, `photoprism_db->/var/lib/mysql`
- Setup notes:
  - The bundled MariaDB service is reached at db:3306; allow it to initialize before opening http://localhost:2342.
  - Admin password and database credentials are demo values. Replace /path/to/photos with the host originals directory before use.
  - photoprism.PHOTOPRISM_ADMIN_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - photoprism.PHOTOPRISM_DATABASE_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - photoprism.PHOTOPRISM_DATABASE_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - photoprism mounts a host path (/path/to/photos); review host-data and privilege exposure before use.
  - db.MYSQL_ROOT_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MYSQL_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MYSQL_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### BookStack

Self-hosted wiki and documentation platform

- Image: `lscr.io/linuxserver/bookstack:latest`
- Platform: `linux/amd64`
- Container name: `bookstack`
- Documentation: https://bookstackapp.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 6875->80/tcp
- Connect: none
- Requirements: none
- Environment: `PUID=1000` (bookstack), `PGID=1000` (bookstack), `TZ=UTC` (bookstack), `APP_URL=http://localhost:6875` (bookstack), `DB_HOST=db` (bookstack), `DB_USER=bookstack` (bookstack), `DB_PASS=bookstack` (bookstack), `DB_DATABASE=bookstack` (bookstack), `MYSQL_ROOT_PASSWORD=root` (db), `MYSQL_DATABASE=bookstack` (db), `MYSQL_USER=bookstack` (db), `MYSQL_PASSWORD=bookstack` (db)
- Credentials: `DB_USER=bookstack` (configured; insecure demo default), `DB_PASS=bookstack` (configured; insecure demo default), `MYSQL_ROOT_PASSWORD=root` (configured; insecure demo default), `MYSQL_USER=bookstack` (configured; insecure demo default), `MYSQL_PASSWORD=bookstack` (configured; insecure demo default)
- Volumes: `bookstack_data->/config`, `bookstack_db->/var/lib/mysql`
- Setup notes:
  - The bundled MariaDB service initializes database bookstack; wait for it before opening http://localhost:6875.
  - BookStack and database credentials are demo values. APP_URL is fixed to localhost:6875; host port 6875 must be reachable from clients.
  - bookstack.DB_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - bookstack.DB_PASS is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MYSQL_ROOT_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MYSQL_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MYSQL_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Minecraft Server

Java Edition Minecraft game server

- Image: `itzg/minecraft-server:latest`
- Platform: `linux/amd64`
- Container name: `minecraft`
- Documentation: https://minecraft.net
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 25565->25565/tcp
- Connect: localhost:25565 (tcp, 25565)
- Requirements: eula
- Environment: `EULA=TRUE` (minecraft), `TYPE=VANILLA` (minecraft), `VERSION=LATEST` (minecraft), `MEMORY=2G` (minecraft)
- Credentials: unknown
- Volumes: `minecraft_data->/data`
- Setup notes:
  - EULA=TRUE accepts the Minecraft EULA and the server initializes its world in minecraft_data on first run.
  - Open the game port at host 25565. TYPE=VANILLA, VERSION=LATEST, and MEMORY=2G are configured; player access/OP credentials are not configured.
  - To run Paper, Fabric, or Forge instead of vanilla, change TYPE to PAPER, FABRIC, or FORGE and recreate the container; the minecraft_data volume is reused. Back up the world before changing TYPE or VERSION, because server software and world formats are not always interchangeable.
  - PAPER, FABRIC, and FORGE download extra server files during first start, and modded servers may need more than the configured MEMORY=2G; raise MEMORY if startup fails or the container is killed for running out of memory.

### Traefik

Cloud-native reverse proxy and load balancer

- Image: `traefik:latest`
- Platform: `linux/amd64`
- Container name: `traefik`
- Documentation: https://traefik.io
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 80->80/tcp, 443->443/tcp, 8080->8080/tcp
- Connect: none
- Requirements: docker_socket
- Environment: unknown
- Credentials: unknown
- Volumes: `/var/run/docker.sock->/var/run/docker.sock`, `traefik_config->/etc/traefik`
- Setup notes:
  - The Docker socket is mounted read/write and no dynamic routes or provider labels are defined in this Compose record; useful routing configuration is missing.
  - Ports 80, 443, and the dashboard port 8080 are exposed. TLS certificates, dashboard authentication, and routing rules are unknown.
  - traefik mounts a host path (/var/run/docker.sock); review host-data and privilege exposure before use.

### Netdata

Real-time server monitoring and dashboards

- Image: `netdata/netdata:latest`
- Platform: `linux/amd64`
- Container name: `netdata`
- Documentation: https://netdata.cloud
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 19999->19999/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `/etc/passwd->/host/etc/passwd`, `/etc/group->/host/etc/group`, `/proc->/host/proc`, `/sys->/host/sys`
- Setup notes:
  - Open http://localhost:19999. Host proc/sys, passwd, and group trees are mounted read-only for host monitoring.
  - SYS_PTRACE and apparmor:unconfined are requested. The host paths and elevated monitoring permissions require review; no login is configured.
  - netdata mounts a host path (/etc/passwd); review host-data and privilege exposure before use.
  - netdata mounts a host path (/etc/group); review host-data and privilege exposure before use.
  - netdata mounts a host path (/proc); review host-data and privilege exposure before use.
  - netdata mounts a host path (/sys); review host-data and privilege exposure before use.

### Forgejo

Lightweight self-hosted Git service

- Image: `codeberg.org/forgejo/forgejo:latest`
- Platform: `linux/amd64`
- Container name: `forgejo`
- Documentation: https://forgejo.org
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 3000->3000/tcp, 2222->22/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `forgejo_data->/data`
- Setup notes:
  - Open http://localhost:3000 and complete initial setup; repository data persists in forgejo_data.
  - SSH is exposed on host port 2222. No database or credentials are configured in Compose; first-run setup is expected.

### Syncthing

Continuous peer-to-peer file synchronization

- Image: `syncthing/syncthing:latest`
- Platform: `linux/amd64`
- Container name: `syncthing`
- Documentation: https://syncthing.net
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8384->8384/tcp, 22000->22000/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `syncthing_data->/var/syncthing`
- Setup notes:
  - Open http://localhost:8384 and configure folders/devices; synchronization data persists in syncthing_data.
  - Host port 22000 is the sync endpoint. No device credentials or host data directories are configured, so peer setup is unknown.

### File Browser

Web-based file management interface

- Image: `filebrowser/filebrowser:latest`
- Platform: `linux/amd64`
- Container name: `filebrowser`
- Documentation: https://filebrowser.org
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8080->80/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `filebrowser_data->/srv`, `filebrowser_database->/database`
- Setup notes:
  - The /srv content and /database state persist in named volumes; populate or replace the storage strategy before use.
  - Open http://localhost:8080. No credentials are configured in Compose; the initial login is image-dependent and unknown.

### Paperless-ngx

Document management with OCR and full-text search

- Image: `ghcr.io/paperless-ngx/paperless-ngx:latest`
- Platform: `linux/amd64`
- Container name: `paperless`
- Documentation: https://docs.paperless-ngx.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8000->8000/tcp
- Connect: none
- Requirements: none
- Environment: `PAPERLESS_REDIS=redis://broker:6379` (paperless), `PAPERLESS_DBHOST=db` (paperless), `PAPERLESS_URL=http://localhost:8000` (paperless), `POSTGRES_DB=paperless` (db), `POSTGRES_USER=paperless` (db), `POSTGRES_PASSWORD=paperless` (db)
- Credentials: `POSTGRES_USER=paperless` (configured; insecure demo default), `POSTGRES_PASSWORD=paperless` (configured; insecure demo default)
- Volumes: `paperless_data->/usr/src/paperless/data`, `paperless_media->/usr/src/paperless/media`, `paperless_db->/var/lib/postgresql/data`
- Setup notes:
  - The Compose record includes Redis broker and PostgreSQL db services; wait for both before opening http://localhost:8000.
  - The database password is a demo value and no Paperless admin credentials or secret key are configured. Consume/import directories are not mounted, so document ingestion paths are unknown.
  - db.POSTGRES_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Stirling-PDF

Self-hosted PDF editing and conversion toolkit

- Image: `stirlingtools/stirling-pdf:latest`
- Platform: `linux/amd64`
- Container name: `stirling-pdf`
- Documentation: https://stirlingpdf.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8080->8080/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `stirling_data->/configs`
- Setup notes:
  - Open http://localhost:8080; application configuration persists in stirling_data mounted at /configs.
  - No login or credentials are configured. Host port 8080 is shared by several templates and may need remapping.

### Mealie

Self-hosted recipe manager and meal planner

- Image: `ghcr.io/mealie-recipes/mealie:latest`
- Platform: `linux/amd64`
- Container name: `mealie`
- Documentation: https://mealie.io
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 9000->9000/tcp
- Connect: none
- Requirements: none
- Environment: `ALLOW_SIGNUP=false` (mealie), `TZ=UTC` (mealie)
- Credentials: unknown
- Volumes: `mealie_data->/app/data`
- Setup notes:
  - Open http://localhost:9000 and complete first-run account setup; data persists in mealie_data.
  - ALLOW_SIGNUP=false means account creation is restricted after initial setup. No initial credentials are supplied; exact bootstrap behavior is unknown.

### Vikunja

Open-source task and project management platform

- Image: `vikunja/vikunja:latest`
- Platform: `linux/amd64`
- Container name: `vikunja`
- Documentation: https://vikunja.io
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 3456->3456/tcp
- Connect: none
- Requirements: none
- Environment: `VIKUNJA_SERVICE_PUBLICURL=http://localhost:3456` (vikunja)
- Credentials: unknown
- Volumes: `vikunja_data->/app/vikunja/files`
- Setup notes:
  - Open http://localhost:3456 and create the first account; files persist in vikunja_data.
  - VIKUNJA_SERVICE_PUBLICURL is fixed to localhost:3456. No database, login, or mail settings are configured; those requirements are unknown.

### Memos

Fast self-hosted note-taking and knowledge capture

- Image: `ghcr.io/usememos/memos:stable`
- Platform: `linux/amd64`
- Container name: `memos`
- Documentation: https://www.usememos.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 5230->5230/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `memos_data->/var/opt/memos`
- Setup notes:
  - Open http://localhost:5230 and complete first-run account setup; data persists in memos_data.
  - No credentials or external database are configured. Host port 5230 is the only declared access path.

### SearXNG

Privacy-respecting metasearch engine

- Image: `searxng/searxng:latest`
- Platform: `linux/amd64`
- Container name: `searxng`
- Documentation: https://searxng.org
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8080->8080/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `searxng_config->/etc/searxng`
- Setup notes:
  - The service mounts the named searxng_config volume at /etc/searxng; usable settings and secret key are not supplied by this record.
  - Open http://localhost:8080. Host port 8080 is shared by many templates; authentication and production-safe settings are unknown.

### ntfy

Simple self-hosted push notification service

- Image: `binwiederhier/ntfy:latest`
- Platform: `linux/amd64`
- Container name: `ntfy`
- Documentation: https://ntfy.sh
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8080->80/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `ntfy_cache->/var/cache/ntfy`
- Setup notes:
  - The command is serve and the cache persists in ntfy_cache; open http://localhost:8080 to inspect the service.
  - No auth configuration, topic policy, or persistent message database is supplied. Host port 8080 may be occupied.

### Gotify

Self-hosted real-time push notification server

- Image: `gotify/server:latest`
- Platform: `linux/amd64`
- Container name: `gotify`
- Documentation: https://gotify.net
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8080->80/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `gotify_data->/app/data`
- Setup notes:
  - Open http://localhost:8080; application state persists in gotify_data.
  - No users, tokens, or authentication settings are configured in Compose. Host port 8080 may be occupied; initial login behavior is unknown.

### Audiobookshelf

Self-hosted audiobook and podcast server

- Image: `ghcr.io/advplyr/audiobookshelf:latest`
- Platform: `linux/amd64`
- Container name: `audiobookshelf`
- Documentation: https://www.audiobookshelf.org
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8080->80/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `audiobookshelf_config->/config`, `audiobookshelf_metadata->/metadata`, `/path/to/audiobooks->/audiobooks`, `/path/to/podcasts->/podcasts`
- Setup notes:
  - Replace /path/to/audiobooks and /path/to/podcasts with host directories before starting; both are mounted into the container.
  - Open http://localhost:8080 and complete first-run account setup. Config and metadata use named volumes; host port 8080 may conflict.
  - audiobookshelf mounts a host path (/path/to/audiobooks); review host-data and privilege exposure before use.
  - audiobookshelf mounts a host path (/path/to/podcasts); review host-data and privilege exposure before use.

### Calibre-Web

Web-based e-book library manager and reader

- Image: `lscr.io/linuxserver/calibre-web:latest`
- Platform: `linux/amd64`
- Container name: `calibre-web`
- Documentation: https://github.com/janeczsupreme/calibre-web
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8083->8083/tcp
- Connect: none
- Requirements: none
- Environment: `PUID=1000` (calibre-web), `PGID=1000` (calibre-web), `TZ=UTC` (calibre-web)
- Credentials: unknown
- Volumes: `calibre_config->/config`, `/path/to/books->/books`
- Setup notes:
  - Replace /path/to/books with the host library directory before starting; it is mounted at /books.
  - Open http://localhost:8083 and point the application at the library database. No credentials are configured; PUID/PGID are 1000.
  - calibre-web mounts a host path (/path/to/books); review host-data and privilege exposure before use.

### Jellyseerr

Media request and discovery tool for Jellyfin and Plex

- Image: `fallenbagel/jellyseerr:latest`
- Platform: `linux/amd64`
- Container name: `jellyseerr`
- Documentation: https://github.com/Fallenbagel/jellyseerr
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 5055->5055/tcp
- Connect: none
- Requirements: none
- Environment: `LOG_LEVEL=info` (jellyseerr), `TZ=UTC` (jellyseerr)
- Credentials: unknown
- Volumes: `jellyseerr_config->/app/config`
- Setup notes:
  - Open http://localhost:5055 and connect it to a Jellyfin or Plex server during first-run setup; neither dependency is included here.
  - No login or media-server credentials are configured. The required external server URL and account are unknown.

### qBittorrent

Open-source BitTorrent client with web interface

- Image: `lscr.io/linuxserver/qbittorrent:latest`
- Platform: `linux/amd64`
- Container name: `qbittorrent`
- Documentation: https://www.qbittorrent.org
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8080->8080/tcp, 6881->6881/tcp
- Connect: none
- Requirements: none
- Environment: `PUID=1000` (qbittorrent), `PGID=1000` (qbittorrent), `TZ=UTC` (qbittorrent), `WEBUI_PORT=8080` (qbittorrent)
- Credentials: unknown
- Volumes: `qbittorrent_config->/config`, `/path/to/data->/data`
- Setup notes:
  - Replace /path/to/data with the host download directory before starting; it is mounted at /data.
  - Open http://localhost:8080. WEBUI_PORT=8080 and PUID/PGID=1000 are configured; initial Web UI credentials are not supplied and are image-dependent.
  - qbittorrent mounts a host path (/path/to/data); review host-data and privilege exposure before use.

### SABnzbd

Usenet download client with web interface

- Image: `lscr.io/linuxserver/sabnzbd:latest`
- Platform: `linux/amd64`
- Container name: `sabnzbd`
- Documentation: https://sabnzbd.org
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8080->8080/tcp
- Connect: none
- Requirements: none
- Environment: `PUID=1000` (sabnzbd), `PGID=1000` (sabnzbd), `TZ=UTC` (sabnzbd)
- Credentials: unknown
- Volumes: `sabnzbd_config->/config`, `/path/to/data->/data`
- Setup notes:
  - Replace /path/to/data with the host download directory before starting; it is mounted at /data.
  - Open http://localhost:8080 and configure a Usenet server during setup. No server credentials are present; host port 8080 may conflict.
  - sabnzbd mounts a host path (/path/to/data); review host-data and privilege exposure before use.

### Homebridge

HomeKit bridge for smart home devices

- Image: `homebridge/homebridge:latest`
- Platform: `linux/amd64`
- Container name: `homebridge`
- Documentation: https://homebridge.io
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8581->8581/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `homebridge_data->/homebridge`
- Setup notes:
  - Open http://localhost:8581 and complete the first-run Homebridge setup; state persists in homebridge_data.
  - No plugin, pairing, or login credentials are configured. Device discovery and host networking requirements are unknown.

### Eclipse Mosquitto

Lightweight MQTT message broker

- Image: `eclipse-mosquitto:2`
- Platform: `linux/amd64`
- Container name: `mosquitto`
- Documentation: https://mosquitto.org
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 1883->1883/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `mosquitto_data->/mosquitto/data`, `mosquitto_config->/mosquitto/config`
- Setup notes:
  - The config volume is mounted at /mosquitto/config but no mosquitto.conf is supplied; create/configure it before relying on broker behavior.
  - Host port 1883 is exposed without credentials in Compose. Authentication, persistence settings, and ACLs are unknown.

### Zigbee2MQTT

Zigbee to MQTT bridge for smart home devices

- Image: `koenkk/zigbee2mqtt:latest`
- Platform: `linux/amd64`
- Container name: `zigbee2mqtt`
- Documentation: https://www.zigbee2mqtt.io
- Verification: `unknown`; runtime test: `failed (app_version=WinContainers in-app session (Wincontainer MCP), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/zigbee2mqtt.md, reason=Bundled Mosquitto broker verified, but the bridge needs a Zigbee coordinator. WSLC has no USB passthrough; expose the adapter over TCP.)`
- Ports: 8080->8080/tcp
- Connect: none
- Requirements: none
- Environment: `TZ=UTC` (zigbee2mqtt)
- Credentials: unknown
- Volumes: `zigbee2mqtt_data->/app/data`, `mosquitto_data->/mosquitto/data`, `mosquitto_config->/mosquitto/config`
- Setup notes:
  - The bundled Mosquitto broker starts alongside Zigbee2MQTT. In /app/data/configuration.yaml set mqtt.server to mqtt://mqtt:1883.
  - A Zigbee coordinator is required. USB passthrough is not available in WinContainers (WSLC), so expose the adapter over TCP (for example with ser2net) and set serial.port to tcp://<host>:<port>. The bridge cannot start fully without a coordinator.
  - Mosquitto starts without authentication or a supplied mosquitto.conf; configure credentials before exposing port 1883.

### MinIO

S3-compatible object storage server

- Image: `quay.io/minio/minio:latest`
- Platform: `linux/amd64`
- Container name: `minio`
- Documentation: https://min.io
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 9000->9000/tcp, 9001->9001/tcp
- Connect: none
- Requirements: none
- Environment: `MINIO_ROOT_USER=minioadmin` (minio), `MINIO_ROOT_PASSWORD=minioadmin` (minio)
- Credentials: `MINIO_ROOT_USER=minioadmin` (configured; insecure demo default), `MINIO_ROOT_PASSWORD=minioadmin` (configured; insecure demo default)
- Volumes: `minio_data->/data`
- Setup notes:
  - The server stores objects in minio_data and exposes the API at http://localhost:9000 plus the console at http://localhost:9001.
  - MINIO_ROOT_USER and MINIO_ROOT_PASSWORD are both minioadmin demo credentials. Replace them before use; ports 9000/9001 may conflict.
  - minio.MINIO_ROOT_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - minio.MINIO_ROOT_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### RabbitMQ

Reliable open-source message broker with management UI

- Image: `rabbitmq:4-management`
- Platform: `linux/amd64`
- Container name: `rabbitmq`
- Documentation: https://www.rabbitmq.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 5672->5672/tcp, 15672->15672/tcp
- Connect: none
- Requirements: none
- Environment: `RABBITMQ_DEFAULT_USER=rabbitmq` (rabbitmq), `RABBITMQ_DEFAULT_PASS=rabbitmq` (rabbitmq)
- Credentials: `RABBITMQ_DEFAULT_USER=rabbitmq` (configured; insecure demo default), `RABBITMQ_DEFAULT_PASS=rabbitmq` (configured; insecure demo default)
- Volumes: `rabbitmq_data->/var/lib/rabbitmq`
- Setup notes:
  - The management UI is available at http://localhost:15672 and AMQP at host port 5672; state persists in rabbitmq_data.
  - rabbitmq/rabbitmq are demo credentials configured by the template. Change them before exposing the broker.
  - rabbitmq.RABBITMQ_DEFAULT_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - rabbitmq.RABBITMQ_DEFAULT_PASS is a literal demo credential from templates.yaml; replace it before non-demo use.

### Open WebUI

Self-hosted web interface for local and remote AI models

- Image: `ghcr.io/open-webui/open-webui:main`
- Platform: `linux/amd64`
- Container name: `open-webui`
- Documentation: https://openwebui.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 3000->8080/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `open_webui_data->/app/backend/data`
- Setup notes:
  - Open http://localhost:3000 and complete first-run account setup; data persists in open_webui_data.
  - No model backend is connected by Compose. Ollama or another compatible endpoint must be configured separately; login credentials are not preconfigured.

### Ollama

Local large language model runtime

- Image: `ollama/ollama:latest`
- Platform: `linux/amd64`
- Container name: `ollama`
- Documentation: https://ollama.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 11434->11434/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `ollama_data->/root/.ollama`
- Setup notes:
  - The model store persists in ollama_data; pull a model after startup before expecting inference responses.
  - The API is exposed on host port 11434 with no authentication configured. GPU/device access is not declared, so acceleration is unknown.

### Headscale

Open-source self-hosted control server for Tailscale clients

- Image: `headscale/headscale:latest`
- Platform: `linux/amd64`
- Container name: `headscale`
- Documentation: https://headscale.net
- Verification: `verified`; runtime test: `passed (app_version=WinContainers in-app session (Wincontainer MCP), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/headscale.md)`
- Ports: 8080->8080/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `headscale_data->/var/lib/headscale`, `./headscale/config.yaml->/etc/headscale/config.yaml`
- Setup notes:
  - Create ./headscale/config.yaml before starting. A minimal config that passes `headscale configtest` is:
server_url: http://localhost:8080
listen_addr: 0.0.0.0:8080
metrics_listen_addr: 127.0.0.1:9090
grpc_listen_addr: 127.0.0.1:50443
noise:
  private_key_path: /var/lib/headscale/noise_private.key
prefixes:
  v4: 100.64.0.0/10
  v6: fd7a:115c:a1e0::/48
  allocation: sequential
database:
  type: sqlite
  sqlite:
    path: /var/lib/headscale/db.sqlite
dns:
  magic_dns: true
  base_domain: headscale.local
  override_local_dns: false
policy:
  mode: file
  path: ""
derp:
  server:
    enabled: false
  urls:
    - https://controlplane.tailscale.com/derpmap/default
log:
  level: info
  - dns.base_domain is required when MagicDNS is enabled, and policy.mode must be set; omitting either makes `headscale serve` exit. Validate changes with `headscale configtest`.
  - Keys and the SQLite database persist in headscale_data. Create a user and pre-auth key with the headscale CLI before connecting Tailscale clients to http://localhost:8080.

### Duplicati

Encrypted, incremental backup client with web interface

- Image: `lscr.io/linuxserver/duplicati:latest`
- Platform: `linux/amd64`
- Container name: `duplicati`
- Documentation: https://www.duplicati.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8200->8200/tcp
- Connect: none
- Requirements: none
- Environment: `PUID=1000` (duplicati), `PGID=1000` (duplicati), `TZ=UTC` (duplicati)
- Credentials: unknown
- Volumes: `duplicati_config->/config`, `/path/to/backups->/backups`, `/path/to/source->/source`
- Setup notes:
  - Replace /path/to/backups and /path/to/source with real host directories before creating a backup job.
  - Open http://localhost:8200 and configure a destination and encryption passphrase during first run. No credentials are configured; PUID/PGID are 1000.
  - duplicati mounts a host path (/path/to/backups); review host-data and privilege exposure before use.
  - duplicati mounts a host path (/path/to/source); review host-data and privilege exposure before use.

### Immich

Self-hosted photo and video backup solution

- Image: `ghcr.io/immich-app/immich-server:release`
- Platform: `linux/amd64`
- Container name: `immich`
- Documentation: https://immich.app
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 2283->2283/tcp
- Connect: none
- Requirements: none
- Environment: `DB_HOST=db` (immich-server), `DB_USERNAME=postgres` (immich-server), `DB_PASSWORD=postgres` (immich-server), `DB_DATABASE=immich` (immich-server), `REDIS_HOST=redis` (immich-server), `POSTGRES_PASSWORD=postgres` (db), `POSTGRES_DB=immich` (db)
- Credentials: `DB_USERNAME=postgres` (configured; insecure demo default), `DB_PASSWORD=postgres` (configured; insecure demo default), `POSTGRES_PASSWORD=postgres` (configured; insecure demo default)
- Volumes: `immich_photos->/usr/src/app/upload`, `immich_db->/var/lib/postgresql/data`
- Setup notes:
  - The bundled PostgreSQL and Redis services must be ready before the Immich server starts; allow a few minutes on first run.
  - Open http://localhost:2283 and create the first admin account; photos persist in immich_photos. DB_USERNAME/DB_PASSWORD are demo credentials.
  - immich-server.DB_USERNAME is a literal demo credential from templates.yaml; replace it before non-demo use.
  - immich-server.DB_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### FreshRSS

Self-hosted RSS feed aggregator and reader

- Image: `freshrss/freshrss:latest`
- Platform: `linux/amd64`
- Container name: `freshrss`
- Documentation: https://freshrss.org
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8080->80/tcp
- Connect: none
- Requirements: none
- Environment: `TZ=UTC` (freshrss), `CRON_MIN=1,31` (freshrss)
- Credentials: unknown
- Volumes: `freshrss_data->/var/www/FreshRSS/data`, `freshrss_extensions->/var/www/FreshRSS/extensions`
- Setup notes:
  - Open http://localhost:8080 and complete the FreshRSS installation wizard; feeds and settings persist in freshrss_data.
  - CRON_MIN=1,31 schedules the feed refresher twice per hour. No admin credentials are preconfigured in Compose; host port 8080 is shared by many templates.

### GitLab CE

Complete DevOps platform with Git, CI/CD, and registry

- Image: `gitlab/gitlab-ce:latest`
- Platform: `linux/amd64`
- Container name: `gitlab`
- Documentation: https://about.gitlab.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8080->80/tcp, 8443->443/tcp, 2222->22/tcp
- Connect: none
- Requirements: none
- Environment: `GITLAB_OMNIBUS_CONFIG=|` (gitlab)
- Credentials: unknown
- Volumes: `gitlab_config->/etc/gitlab`, `gitlab_logs->/var/log/gitlab`, `gitlab_data->/var/opt/gitlab`
- Setup notes:
  - First run initializes the GitLab configuration and data directories; allow 3-5 minutes for startup before accessing http://localhost:8080.
  - external_url is set to http://localhost:8080. The initial root password is generated and shown during first access; SSH is exposed on host port 2222 as an alternative.

### RustDesk Server

Self-hosted remote desktop server

- Image: `rustdesk/rustdesk-server:latest`
- Platform: `linux/amd64`
- Container name: `rustdesk`
- Documentation: https://rustdesk.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 21115->21115/tcp, 21116->21116/tcp, 21116->21116/udp, 21118->21118/tcp, 21117->21117/tcp, 21119->21119/tcp
- Connect: localhost:21116 (udp, 21116)
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `rustdesk_data->/data`, `rustdesk_data->/data`
- Setup notes:
  - The hbbs (signal) and hbbr (relay) services share the rustdesk_data volume; both must be running for peer-to-peer connections.
  - Ports 21115-21119 are used for remote desktop protocol. No relays, keys, or authentication are configured in Compose; replace rustdesk.example.com with the actual server address in hbbs command if needed.

### Shlink

Self-hosted URL shortener with REST API

- Image: `shlinkio/shlink:latest`
- Platform: `linux/amd64`
- Container name: `shlink`
- Documentation: https://shlink.io
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8080->8080/tcp
- Connect: none
- Requirements: none
- Environment: `DEFAULT_DOMAIN=localhost:8080` (shlink), `IS_HTTPS_ENABLED=false` (shlink), `DB_DRIVER=postgres` (shlink), `DB_HOST=db` (shlink), `DB_NAME=shlink` (shlink), `DB_USER=shlink` (shlink), `DB_PASSWORD=shlink` (shlink), `POSTGRES_DB=shlink` (db), `POSTGRES_USER=shlink` (db), `POSTGRES_PASSWORD=shlink` (db)
- Credentials: `DB_USER=shlink` (configured; insecure demo default), `DB_PASSWORD=shlink` (configured; insecure demo default), `POSTGRES_USER=shlink` (configured; insecure demo default), `POSTGRES_PASSWORD=shlink` (configured; insecure demo default)
- Volumes: `shlink_data->/etc/shlink`, `shlink_db->/var/lib/postgresql/data`
- Setup notes:
  - The bundled PostgreSQL service initializes database shlink; wait for it before accessing the API at http://localhost:8080.
  - DEFAULT_DOMAIN is localhost:8080 and database credentials are demo values. Short URLs created via the API will use the configured domain; the web interface is available through a separate Shlink web-client.
  - shlink.DB_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - shlink.DB_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Grocy

Household management and grocery tracking

- Image: `ghcr.io/grocy/grocy:latest`
- Platform: `linux/amd64`
- Container name: `grocy`
- Documentation: https://grocy.info
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 9283->80/tcp
- Connect: none
- Requirements: none
- Environment: `TZ=UTC` (grocy)
- Credentials: unknown
- Volumes: `grocy_data->/var/www/html/data`, `grocy_plugins->/var/www/html/plugins`
- Setup notes:
  - Open http://localhost:9283 and register the first user; household data persists in grocy_data.
  - No demo credentials are supplied. Default location and stock settings are image-dependent; plugins directory is empty by default.

### Umami

Simple, fast, privacy-focused web analytics

- Image: `ghcr.io/umami-software/umami:latest`
- Platform: `linux/amd64`
- Container name: `umami`
- Documentation: https://umami.is
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 3000->3000/tcp
- Connect: none
- Requirements: none
- Environment: `DATABASE_URL=postgresql://umami:umami@db:5432/umami` (umami), `DATABASE_TYPE=postgresql` (umami), `APP_SECRET=change-me-to-a-random-string` (umami), `POSTGRES_DB=umami` (db), `POSTGRES_USER=umami` (db), `POSTGRES_PASSWORD=umami` (db)
- Credentials: `APP_SECRET=change-me-to-a-random-string` (configured; insecure demo default), `POSTGRES_USER=umami` (configured; insecure demo default), `POSTGRES_PASSWORD=umami` (configured; insecure demo default)
- Volumes: `umami_db->/var/lib/postgresql/data`
- Setup notes:
  - The bundled PostgreSQL service initializes database umami; wait for it before opening http://localhost:3000.
  - APP_SECRET must be changed before production use. Database credentials are demo values; host port 3000 may conflict with other templates.
  - umami.APP_SECRET is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Joplin Server

Note-taking and to-do app with synchronization

- Image: `joplin/server:latest`
- Platform: `linux/amd64`
- Container name: `joplin`
- Documentation: https://joplinapp.org
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 22300->22300/tcp
- Connect: none
- Requirements: none
- Environment: `APP_BASE_URL=http://localhost:22300` (joplin), `DB_CLIENT=pg` (joplin), `POSTGRES_PASSWORD=joplin` (joplin), `POSTGRES_DATABASE=joplin` (joplin), `POSTGRES_USER=joplin` (joplin), `POSTGRES_PORT=5432` (joplin), `POSTGRES_HOST=db` (joplin), `POSTGRES_DB=joplin` (db), `POSTGRES_USER=joplin` (db), `POSTGRES_PASSWORD=joplin` (db)
- Credentials: `POSTGRES_PASSWORD=joplin` (configured; insecure demo default), `POSTGRES_USER=joplin` (configured; insecure demo default), `POSTGRES_USER=joplin` (configured; insecure demo default), `POSTGRES_PASSWORD=joplin` (configured; insecure demo default)
- Volumes: `joplin_data->/home/joplin/data`, `joplin_db->/var/lib/postgresql/data`
- Setup notes:
  - The bundled PostgreSQL service initializes database joplin; wait for it before accessing the API at http://localhost:22300.
  - All database credentials are demo values. APP_BASE_URL is fixed to localhost:22300; mail and email sync settings are not configured.
  - joplin.POSTGRES_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - joplin.POSTGRES_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Outline

Modern knowledge base and wiki for teams

- Image: `outlinewiki/outline:latest`
- Platform: `linux/amd64`
- Container name: `outline`
- Documentation: https://getoutline.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 3000->3000/tcp
- Connect: none
- Requirements: none
- Environment: `PGSSLMODE=disable` (outline), `DB_URL=postgres://outline:outline@db:5432/outline` (outline), `SECRET_KEY=change-me-to-a-random-string` (outline), `UTILS_SECRET=change-me-to-another-random-string` (outline), `REDIS_URL=redis://redis:6379` (outline), `URL=http://localhost:3000` (outline), `POSTGRES_DB=outline` (db), `POSTGRES_USER=outline` (db), `POSTGRES_PASSWORD=outline` (db)
- Credentials: `SECRET_KEY=change-me-to-a-random-string` (configured; insecure demo default), `UTILS_SECRET=change-me-to-another-random-string` (configured; insecure demo default), `POSTGRES_USER=outline` (configured; insecure demo default), `POSTGRES_PASSWORD=outline` (configured; insecure demo default)
- Volumes: `outline_data->/var/lib/outline/data`, `outline_db->/var/lib/postgresql/data`
- Setup notes:
  - The bundled PostgreSQL and Redis services must be ready before Outline starts; allow their initialization on first run.
  - Open http://localhost:3000 after startup. SECRET_KEY and UTILS_SECRET must be changed before production use; Slack/OIDC SSO and email are not configured.
  - outline.SECRET_KEY is a literal demo credential from templates.yaml; replace it before non-demo use.
  - outline.UTILS_SECRET is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Lidarr

Music collection manager and download automator

- Image: `lscr.io/linuxserver/lidarr:latest`
- Platform: `linux/amd64`
- Container name: `lidarr`
- Documentation: https://lidarr.audio
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8686->8686/tcp
- Connect: none
- Requirements: none
- Environment: `PUID=1000` (lidarr), `PGID=1000` (lidarr), `TZ=UTC` (lidarr)
- Credentials: unknown
- Volumes: `lidarr_config->/config`, `/path/to/music->/music`, `/path/to/downloads->/downloads`
- Setup notes:
  - Replace /path/to/music and /path/to/downloads with host directories before starting; both are mounted into the container.
  - Open http://localhost:8686 and complete application setup. No login is configured in Compose; PUID/PGID are 1000 and download client settings are unknown.
  - lidarr mounts a host path (/path/to/music); review host-data and privilege exposure before use.
  - lidarr mounts a host path (/path/to/downloads); review host-data and privilege exposure before use.

### Bazarr

Subtitle management and download tool for Sonarr and Radarr

- Image: `lscr.io/linuxserver/bazarr:latest`
- Platform: `linux/amd64`
- Container name: `bazarr`
- Documentation: https://bazarr.media
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 6767->6767/tcp
- Connect: none
- Requirements: none
- Environment: `PUID=1000` (bazarr), `PGID=1000` (bazarr), `TZ=UTC` (bazarr)
- Credentials: unknown
- Volumes: `bazarr_config->/config`, `/path/to/movies->/movies`, `/path/to/tv->/tv`
- Setup notes:
  - Replace /path/to/movies and /path/to/tv with host media directories before starting; both are mounted into the container.
  - Open http://localhost:6767 and configure Sonarr/Radarr connections during setup. No credentials are configured; PUID/PGID are 1000.
  - bazarr mounts a host path (/path/to/movies); review host-data and privilege exposure before use.
  - bazarr mounts a host path (/path/to/tv); review host-data and privilege exposure before use.

### Jackett

Torrent indexer proxy and search aggregator

- Image: `lscr.io/linuxserver/jackett:latest`
- Platform: `linux/amd64`
- Container name: `jackett`
- Documentation: https://github.com/Jackett/Jackett
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 9117->9117/tcp
- Connect: none
- Requirements: none
- Environment: `PUID=1000` (jackett), `PGID=1000` (jackett), `TZ=UTC` (jackett)
- Credentials: unknown
- Volumes: `jackett_config->/config`, `/path/to/downloads->/downloads`
- Setup notes:
  - Replace /path/to/downloads with the host download directory before starting; it is mounted at /downloads.
  - Open http://localhost:9117 and configure indexers during setup. No credentials are configured; PUID/PGID are 1000.
  - jackett mounts a host path (/path/to/downloads); review host-data and privilege exposure before use.

### NocoDB

Open-source Airtable alternative for building databases

- Image: `nocodb/nocodb:latest`
- Platform: `linux/amd64`
- Container name: `nocodb`
- Documentation: https://nocodb.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8080->8080/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `nocodb_data->/usr/app/data`
- Setup notes:
  - Open http://localhost:8080 and create the first project; data persists in nocodb_data using the built-in SQLite store.
  - No external database, email, or credentials are configured. Production use should add a PostgreSQL backend; host port 8080 may conflict.

### InfluxDB

Time-series database for metrics and events

- Image: `influxdb:latest`
- Platform: `linux/amd64`
- Container name: `influxdb`
- Documentation: https://influxdata.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8086->8086/tcp
- Connect: none
- Requirements: none
- Environment: `INFLUXDB_DB=metrics` (influxdb), `INFLUXDB_ADMIN_USER=admin` (influxdb), `INFLUXDB_ADMIN_PASSWORD=admin123` (influxdb)
- Credentials: `INFLUXDB_ADMIN_USER=admin` (configured; insecure demo default), `INFLUXDB_ADMIN_PASSWORD=admin123` (configured; insecure demo default)
- Volumes: `influxdb_data->/var/lib/influxdb2`
- Setup notes:
  - Open http://localhost:8086 and complete the initial onboarding; time-series data persists in influxdb_data.
  - INFLUXDB_ADMIN_USER and INFLUXDB_ADMIN_PASSWORD are demo credentials. Buckets, tokens, and retention policies are not configured by Compose.
  - influxdb.INFLUXDB_ADMIN_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - influxdb.INFLUXDB_ADMIN_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Frigate

AI-powered NVR for IP cameras with object detection

- Image: `ghcr.io/blakeblackshear/frigate:stable`
- Platform: `linux/amd64`
- Container name: `frigate`
- Documentation: https://frigate.video
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 5000->5000/tcp, 1935->1935/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `frigate_config->/config`, `frigate_media->/media/frigate`, `/etc/localtime->/etc/localtime`, `type-> tmpfs`
- Setup notes:
  - Known hardware dependency: Frigate requires a GPU or AI accelerator (e.g., Google Coral) for real-time object detection.
  - The config volume is mounted at /config but no frigate.yml is supplied; create one before first run with camera feeds and detection zones. HTTP and RTMP ports are exposed.
  - frigate mounts a host path (/etc/localtime); review host-data and privilege exposure before use.

### Activepieces

No-code workflow automation platform

- Image: `activepieces/activepieces:latest`
- Platform: `linux/amd64`
- Container name: `activepieces`
- Documentation: https://activepieces.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8080->80/tcp
- Connect: none
- Requirements: none
- Environment: `AP_ENCRYPTION_KEY=change-me-to-a-random-string` (activepieces), `AP_JWT_SECRET=change-me-to-another-string` (activepieces), `AP_POSTGRES_DATABASE=activepieces` (activepieces), `AP_POSTGRES_HOST=db` (activepieces), `AP_POSTGRES_PORT=5432` (activepieces), `AP_POSTGRES_USERNAME=activepieces` (activepieces), `AP_POSTGRES_PASSWORD=activepieces` (activepieces), `POSTGRES_DB=activepieces` (db), `POSTGRES_USER=activepieces` (db), `POSTGRES_PASSWORD=activepieces` (db)
- Credentials: `AP_ENCRYPTION_KEY=change-me-to-a-random-string` (configured; insecure demo default), `AP_JWT_SECRET=change-me-to-another-string` (configured; insecure demo default), `AP_POSTGRES_USERNAME=activepieces` (configured; insecure demo default), `AP_POSTGRES_PASSWORD=activepieces` (configured; insecure demo default), `POSTGRES_USER=activepieces` (configured; insecure demo default), `POSTGRES_PASSWORD=activepieces` (configured; insecure demo default)
- Volumes: `activepieces_data->/usr/src/app/dist/packages`, `activepieces_db->/var/lib/postgresql/data`
- Setup notes:
  - Open http://localhost:8080 and complete the initial setup after the PostgreSQL database initializes.
  - Change AP_ENCRYPTION_KEY and AP_JWT_SECRET before exposing the platform; bundled database credentials are demo values.
  - activepieces.AP_ENCRYPTION_KEY is a literal demo credential from templates.yaml; replace it before non-demo use.
  - activepieces.AP_JWT_SECRET is a literal demo credential from templates.yaml; replace it before non-demo use.
  - activepieces.AP_POSTGRES_USERNAME is a literal demo credential from templates.yaml; replace it before non-demo use.
  - activepieces.AP_POSTGRES_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Changedetection.io

Monitor websites for changes and get notifications

- Image: `ghcr.io/dgtlmoon/changedetection.io:latest`
- Platform: `linux/amd64`
- Container name: `changedetection`
- Documentation: https://changedetection.io
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 5000->5000/tcp
- Connect: none
- Requirements: none
- Environment: `PUID=1000` (changedetection), `PGID=1000` (changedetection)
- Credentials: unknown
- Volumes: `changedetection_data->/datastore`
- Setup notes:
  - Open http://localhost:5000 and create the first account; watch data persists in changedetection_data.
  - No SMTP or notification providers are configured. PUID/PGID are 1000; host port 5000 must be reachable from monitoring sources.

### PostHog

Product analytics, feature flags, and session recording

- Image: `posthog/posthog:latest`
- Platform: `linux/amd64`
- Container name: `posthog`
- Documentation: https://posthog.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8000->8000/tcp
- Connect: none
- Requirements: none
- Environment: `POSTHOG_REDIS_HOST=redis` (posthog), `POSTHOG_POSTGRES_HOST=db` (posthog), `POSTHOG_DB_NAME=posthog` (posthog), `POSTHOG_DB_USER=posthog` (posthog), `POSTHOG_DB_PASSWORD=posthog` (posthog), `SECRET_KEY=insecure-demo-secret-key-change-me` (posthog), `CLICKHOUSE_HOST=clickhouse` (posthog), `CLICKHOUSE_DATABASE=posthog` (posthog), `CLICKHOUSE_USER=posthog` (posthog), `CLICKHOUSE_PASSWORD=posthog` (posthog), `CLICKHOUSE_SECURE=false` (posthog), `POSTGRES_DB=posthog` (db), `POSTGRES_USER=posthog` (db), `POSTGRES_PASSWORD=posthog` (db), `CLICKHOUSE_DB=posthog` (clickhouse), `CLICKHOUSE_USER=posthog` (clickhouse), `CLICKHOUSE_PASSWORD=posthog` (clickhouse)
- Credentials: `POSTHOG_DB_USER=posthog` (configured; insecure demo default), `POSTHOG_DB_PASSWORD=posthog` (configured; insecure demo default), `SECRET_KEY=insecure-demo-secret-key-change-me` (configured; insecure demo default), `CLICKHOUSE_USER=posthog` (configured; insecure demo default), `CLICKHOUSE_PASSWORD=posthog` (configured; insecure demo default), `POSTGRES_USER=posthog` (configured; insecure demo default), `POSTGRES_PASSWORD=posthog` (configured; insecure demo default), `CLICKHOUSE_USER=posthog` (configured; insecure demo default), `CLICKHOUSE_PASSWORD=posthog` (configured; insecure demo default)
- Volumes: `posthog_data->/var/lib/posthog`, `posthog_db->/var/lib/postgresql/data`, `clickhouse_data->/var/lib/clickhouse`
- Setup notes:
  - The bundled PostgreSQL, Redis and ClickHouse services start alongside PostHog; allow several minutes for database migrations before accessing http://localhost:8000.
  - Database credentials and SECRET_KEY are demo values. PostHog's ClickHouse migrations also expect a replicated-table cluster and Keeper configuration, so startup may not complete with this minimal stack. SMTP, SSO, and feature-flag configuration are not supplied; first access creates the initial organization and user.
  - posthog.POSTHOG_DB_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - posthog.POSTHOG_DB_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - posthog.SECRET_KEY is a literal demo credential from templates.yaml; replace it before non-demo use.
  - posthog.CLICKHOUSE_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - posthog.CLICKHOUSE_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - clickhouse.CLICKHOUSE_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - clickhouse.CLICKHOUSE_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Wallabag

Self-hosted read-it-later and article saving service

- Image: `wallabag/wallabag:latest`
- Platform: `linux/amd64`
- Container name: `wallabag`
- Documentation: https://wallabag.org
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8080->80/tcp
- Connect: none
- Requirements: none
- Environment: `SYMFONY__ENV__DATABASE_DRIVER=pdo_pgsql` (wallabag), `SYMFONY__ENV__DATABASE_HOST=db` (wallabag), `SYMFONY__ENV__DATABASE_PORT=5432` (wallabag), `SYMFONY__ENV__DATABASE_NAME=wallabag` (wallabag), `SYMFONY__ENV__DATABASE_USER=wallabag` (wallabag), `SYMFONY__ENV__DATABASE_PASSWORD=wallabag` (wallabag), `SYMFONY__ENV__MAILER_HOST=127.0.0.1` (wallabag), `SYMFONY__ENV__MAILER_USER=~` (wallabag), `SYMFONY__ENV__MAILER_PASSWORD=~` (wallabag), `DOMAIN_NAME=http://localhost:8080` (wallabag), `POSTGRES_DB=wallabag` (db), `POSTGRES_USER=wallabag` (db), `POSTGRES_PASSWORD=wallabag` (db)
- Credentials: `SYMFONY__ENV__DATABASE_USER=wallabag` (configured; insecure demo default), `SYMFONY__ENV__DATABASE_PASSWORD=wallabag` (configured; insecure demo default), `SYMFONY__ENV__MAILER_USER=~` (configured; insecure demo default), `SYMFONY__ENV__MAILER_PASSWORD=~` (configured; insecure demo default), `POSTGRES_USER=wallabag` (configured; insecure demo default), `POSTGRES_PASSWORD=wallabag` (configured; insecure demo default)
- Volumes: `wallabag_data->/var/www/wallabag/data`, `wallabag_db->/var/lib/postgresql/data`
- Setup notes:
  - The bundled PostgreSQL service initializes database wallabag; allow database setup before completing the installer at http://localhost:8080.
  - All database credentials are demo values. DOMAIN_NAME is set to http://localhost:8080 and mailer settings are left unconfigured (127.0.0.1 placeholder).
  - wallabag.SYMFONY__ENV__DATABASE_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - wallabag.SYMFONY__ENV__DATABASE_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - wallabag.SYMFONY__ENV__MAILER_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - wallabag.SYMFONY__ENV__MAILER_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Mattermost

Self-hosted team collaboration and messaging platform

- Image: `mattermost/mattermost-team-edition:latest`
- Platform: `linux/amd64`
- Container name: `mattermost`
- Documentation: https://mattermost.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8065->8065/tcp
- Connect: none
- Requirements: none
- Environment: `MM_USERNAME=mmuser` (mattermost), `MM_PASSWORD=mmuser_password` (mattermost), `MM_DBNAME=mattermost` (mattermost), `MM_SQLSETTINGS_DATASOURCE=postgres://mmuser:mmuser_password@db:5432/mattermost?sslmode=disable` (mattermost), `POSTGRES_DB=mattermost` (db), `POSTGRES_USER=mmuser` (db), `POSTGRES_PASSWORD=mmuser_password` (db)
- Credentials: `MM_USERNAME=mmuser` (configured; insecure demo default), `MM_PASSWORD=mmuser_password` (configured; insecure demo default), `POSTGRES_USER=mmuser` (configured; insecure demo default), `POSTGRES_PASSWORD=mmuser_password` (configured; insecure demo default)
- Volumes: `mattermost_config->/mattermost/config`, `mattermost_data->/mattermost/data`, `mattermost_logs->/mattermost/logs`, `mattermost_plugins->/mattermost/client-plugins`, `mattermost_db->/var/lib/postgresql/data`
- Setup notes:
  - The bundled PostgreSQL service initializes database mattermost; allow database initialization before accessing http://localhost:8065.
  - MM_USERNAME and MM_PASSWORD are demo database credentials. No admin account, email, or team settings are configured in Compose.
  - mattermost.MM_USERNAME is a literal demo credential from templates.yaml; replace it before non-demo use.
  - mattermost.MM_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### NATS

Lightweight high-performance publish/subscribe message broker

- Image: `nats:latest`
- Platform: `linux/amd64`
- Container name: `nats`
- Documentation: https://nats.io
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 4222->4222/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: unknown
- Setup notes:
  - Open http://localhost:4222 to reach the NATS client port; no HTTP UI is exposed by this image.
  - Connect clients on host port 4222. Authentication and TLS are not configured by this Compose record; secure the broker before exposing it.

### Kafka

Distributed event streaming platform for high-throughput pipelines

- Image: `bitnami/kafka:latest`
- Platform: `linux/amd64`
- Container name: `kafka`
- Documentation: https://kafka.apache.org
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 9092->9092/tcp
- Connect: none
- Requirements: none
- Environment: `KAFKA_CFG_NODE_ID=1` (kafka), `KAFKA_CFG_PROCESS_ROLES=controller,broker` (kafka), `KAFKA_CFG_CONTROLLER_QUORUM_VOTERS=1@localhost:9093` (kafka), `KAFKA_CFG_LISTENERS=PLAINTEXT://:9092,CONTROLLER://:9093` (kafka), `KAFKA_CFG_ADVERTISED_LISTENERS=PLAINTEXT://localhost:9092` (kafka), `KAFKA_CFG_LISTENER_SECURITY_PROTOCOL_MAP=CONTROLLER:PLAINTEXT,PLAINTEXT:PLAINTEXT` (kafka), `KAFKA_CFG_CONTROLLER_LISTENER_NAMES=CONTROLLER` (kafka), `ALLOW_PLAINTEXT_LISTENER=yes` (kafka)
- Credentials: unknown
- Volumes: unknown
- Setup notes:
  - The broker listens for client traffic on host port 9092 and uses an internal controller listener on 9093.
  - ALLOW_PLAINTEXT_LISTENER=yes enables unauthenticated plaintext access; replace it with TLS/SASL before any non-local use.

### LM Studio

Local AI model server exposing an OpenAI-compatible API

- Image: `lmstudio/server:latest`
- Platform: `linux/amd64`
- Container name: `lm-studio`
- Documentation: https://lmstudio.ai
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 1234->1234/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: unknown
- Setup notes:
  - Open http://localhost:1234 to use the OpenAI-compatible local model server after loading a model.
  - No authentication is configured in Compose; the API is exposed on host port 1234. GPU/accelerator access is not declared.

### vLLM

High-throughput LLM inference server with OpenAI-compatible API

- Image: `vllm/vllm-openai:latest`
- Platform: `linux/amd64`
- Container name: `vllm`
- Documentation: https://docs.vllm.ai
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8000->8000/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: unknown
- Setup notes:
  - Open http://localhost:8000 for the OpenAI-compatible inference API after starting a served model.
  - No authentication or TLS is configured; the API is exposed on host port 8000. GPU/accelerator access is not declared.

### Text Generation WebUI

Web interface for running local large language models (oobabooga)

- Image: `oobabooga/text-generation-webui:latest`
- Platform: `linux/amd64`
- Container name: `tgwui`
- Documentation: https://github.com/oobabooga/text-generation-webui
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 7860->7860/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: unknown
- Setup notes:
  - Open http://localhost:7860 to use the local LLM web interface after loading a model.
  - No authentication is configured in Compose; the UI is exposed on host port 7860. Model storage and GPU access are not declared.

### Node.js App

Node.js application runtime starter template

- Image: `node:latest`
- Platform: `linux/amd64`
- Container name: `nodeapp`
- Documentation: https://nodejs.org
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8080->8080/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: unknown
- Setup notes:
  - This starter runs the node:latest image with no application code or command; supply your own CMD/entrypoint to serve traffic.
  - Host port 8080 is shared by many templates and may need remapping. No login or credentials are configured.

### FastAPI

Python FastAPI application server starter template

- Image: `tiangolo/uvicorn-gunicorn-fastapi:latest`
- Platform: `linux/amd64`
- Container name: `fastapi`
- Documentation: https://fastapi.tiangolo.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8000->8000/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: unknown
- Setup notes:
  - Open http://localhost:8000 to reach the uvicorn/gunicorn FastAPI server; supply your own application module to serve.
  - No application code or authentication is configured in Compose; host port 8000 is shared by several templates.

### ASP.NET

ASP.NET Core application runtime starter template

- Image: `mcr.microsoft.com/dotnet/aspnet:latest`
- Platform: `linux/amd64`
- Container name: `aspnet`
- Documentation: https://dotnet.microsoft.com/apps/aspnet
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 5000->5000/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: unknown
- Setup notes:
  - Open http://localhost:5000 to reach the ASP.NET Core runtime; supply your own application DLL/entrypoint to serve.
  - No application code or authentication is configured in Compose; host port 5000 may be occupied by another service.

### Strapi

Headless CMS built on Node.js

- Image: `strapi/strapi:latest`
- Platform: `linux/amd64`
- Container name: `strapi`
- Documentation: https://strapi.io
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 1337->1337/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: unknown
- Setup notes:
  - Open http://localhost:1337 to access the Strapi admin after the first-run setup.
  - No admin credentials or database connection are configured in this minimal Compose record; complete the setup in the UI.

### Jenkins

Automation server for building and deploying CI/CD pipelines

- Image: `jenkins/jenkins:lts`
- Platform: `linux/amd64`
- Container name: `jenkins`
- Documentation: https://www.jenkins.io
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8082->8080/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: unknown
- Setup notes:
  - First run prints the initial administrator password to the container logs; use it to unlock http://localhost:8082.
  - No credentials are preconfigured in Compose; the web UI on host port 8082 may conflict with other local services.

### Gitea Actions Runner

Self-hosted CI runner for an existing Gitea instance

- Image: `gitea/act_runner:latest`
- Platform: `linux/amd64`
- Container name: `gitea-runner`
- Documentation: https://about.gitea.com
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: unknown
- Connect: none
- Requirements: none
- Environment: `GITEA_INSTANCE_URL=http://host.docker.internal:3000` (runner), `GITEA_RUNNER_REGISTRATION_TOKEN=replace-with-your-runner-token` (runner), `GITEA_RUNNER_NAME=wincontainer-runner` (runner)
- Credentials: `GITEA_RUNNER_REGISTRATION_TOKEN=replace-with-your-runner-token` (configured; insecure demo default)
- Volumes: `runner_data->/data`
- Setup notes:
  - This template runs only the act_runner; it connects to an existing Gitea instance instead of starting a second one.
  - Set GITEA_INSTANCE_URL and GITEA_RUNNER_REGISTRATION_TOKEN before starting; the token comes from Gitea Site Administration -> Actions -> Runners. The placeholder token is not valid.
  - Runner state persists in runner_data. No ports are exposed by the runner.
  - runner.GITEA_RUNNER_REGISTRATION_TOKEN is a literal demo credential from templates.yaml; replace it before non-demo use.

### Vault

Secrets management and encryption as a service

- Image: `vault:latest`
- Platform: `linux/amd64`
- Container name: `vault`
- Documentation: https://www.vaultproject.io
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8200->8200/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: unknown
- Setup notes:
  - The Vault listener is exposed on host port 8200; initialize and unseal it before use.
  - No TLS, storage backend, or root token policy is configured in this minimal Compose record; secure the server before exposing it. Host port 8200 may conflict with Duplicati.

### Keycloak

Identity and access management provider for modern applications

- Image: `quay.io/keycloak/keycloak:latest`
- Platform: `linux/amd64`
- Container name: `keycloak`
- Documentation: https://www.keycloak.org
- Verification: `partially_verified`; runtime test: `not_run`
- Ports: 8083->8080/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: unknown
- Setup notes:
  - Open http://localhost:8083 to access the Keycloak admin console after first run.
  - No admin credentials or database are configured in this minimal Compose record; complete realm setup in the UI. Host port 8083 may conflict with Heimdall or Calibre-Web.

### Minecraft Bedrock

Bedrock Edition Minecraft game server

- Image: `itzg/minecraft-bedrock-server:latest`
- Platform: `linux/amd64`
- Container name: `minecraft-bedrock`
- Documentation: https://github.com/itzg/docker-minecraft-bedrock-server
- Verification: `verified`; runtime test: `passed (app_version=WinContainers in-app session (Wincontainer MCP), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/minecraft-bedrock.md)`
- Ports: 19132->19132/tcp, 19140-19155:19140-19155->?/udp
- Connect: localhost:19132 (tcp, 19132)
- Requirements: eula
- Environment: `EULA=TRUE` (bedrock), `SERVER_NAME=WinContainers` (bedrock), `GAMEMODE=survival` (bedrock), `DIFFICULTY=normal` (bedrock), `SERVER_UDP_PORTS=19140-19155` (bedrock)
- Credentials: unknown
- Volumes: `minecraft_bedrock_data->/data`
- Setup notes:
  - EULA=TRUE accepts the Minecraft EULA. The Bedrock server software is downloaded from Mojang at startup, so the first start needs internet access and takes longer than later starts.
  - This image uses the NetherNet transport: clients connect to TCP 19132 for the signaling handshake, then use a UDP gameplay port from the published 19140-19155 range (SERVER_UDP_PORTS). Do not open or document only UDP 19132; that is the legacy RakNet model. Publish TCP 19132 and the full UDP range, and allow both through the host firewall.
  - The allow list is enabled by default and starts empty, so every player is refused until you add gamertags/XUIDs (allowlist add or ALLOW_LIST_USERS) or deliberately set ALLOW_LIST=false.
  - On a Docker bridge network, if clients cannot reach the UDP ports the server advertises, set SERVER_UDP_PORTS to the host LAN IP followed by the same range on both sides (for example 192.168.1.10:19140-19155:19140-19155) and recreate the container.
  - The world and server configuration persist in the minecraft_bedrock_data volume mounted at /data; removing the volume deletes the world.

### Valheim

Dedicated Valheim game server with automatic updates and world backups

- Image: `lloesche/valheim-server:latest`
- Platform: `linux/amd64`
- Container name: `valheim`
- Documentation: https://github.com/community-valheim-tools/valheim-server-docker
- Verification: `verified`; runtime test: `passed (app_version=WinContainers in-app session (Wincontainer MCP), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/valheim.md)`
- Ports: 2456->2456/udp, 2457->2457/udp
- Connect: localhost:2456 (udp, 2456), localhost:2457 (udp, 2457)
- Requirements: none
- Environment: `SERVER_NAME=WinContainers` (valheim), `WORLD_NAME=WinContainers` (valheim), `SERVER_PASS=change-me` (valheim), `SERVER_PUBLIC=false` (valheim)
- Credentials: `SERVER_PASS=change-me` (configured; insecure demo default)
- Volumes: `valheim_config->/config`, `valheim_data->/opt/valheim`
- Setup notes:
  - The first start downloads the Valheim dedicated server from Steam (about 2 GB) and takes several minutes; wait for the log line 'Game server connected' before joining.
  - Join by IP on UDP 2456. UDP 2457 is the query port and must also be reachable; SERVER_PUBLIC=false keeps the server out of the public browser.
  - Change SERVER_PASS before use (minimum 5 characters). World saves, admins, and backups persist in valheim_config; the downloaded server and SteamCMD cache persist in valheim_data.
  - valheim.SERVER_PASS is a literal demo credential from templates.yaml; replace it before non-demo use.

### Palworld

Dedicated Palworld game server with REST API and automatic backups

- Image: `thijsvanloef/palworld-server-docker:latest`
- Platform: `linux/amd64`
- Container name: `palworld`
- Documentation: https://github.com/thijsvanloef/palworld-server-docker
- Verification: `verified`; runtime test: `passed (app_version=WinContainers in-app session (Wincontainer MCP), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/palworld.md)`
- Ports: 8211->8211/udp, 27015->27015/udp
- Connect: localhost:8211 (udp, 8211), localhost:27015 (udp, 27015)
- Requirements: none
- Environment: `SERVER_NAME=WinContainers` (palworld), `SERVER_PASSWORD=change-me` (palworld), `ADMIN_PASSWORD=change-me-admin` (palworld), `COMMUNITY=false` (palworld)
- Credentials: `SERVER_PASSWORD=change-me` (configured; insecure demo default), `ADMIN_PASSWORD=change-me-admin` (configured; insecure demo default)
- Volumes: `palworld_data->/palworld`
- Setup notes:
  - The first start downloads the Palworld dedicated server (about 4.5 GB) and generates the world; allow several minutes and wait for 'Running Palworld dedicated server on :8211'.
  - Allocate at least 8 GB RAM, preferably 16 GB or more; upstream recommends 16 GB minimum and 32 GB for stable operation.
  - Join on UDP 8211. UDP 27015 is the Steam query port for the community server browser. The REST API on 8212/tcp is intentionally not published.
  - COMMUNITY=false keeps the server out of the community browser. Change SERVER_PASSWORD and ADMIN_PASSWORD before use; saves, config, and backups persist in palworld_data.
  - palworld.SERVER_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - palworld.ADMIN_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Homepage

Customizable dashboard for homelab services, bookmarks, and widgets

- Image: `ghcr.io/gethomepage/homepage:latest`
- Platform: `linux/amd64`
- Container name: `homepage`
- Documentation: https://gethomepage.dev
- Verification: `verified`; runtime test: `passed (app_version=v2.10.0, windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/homepage.md)`
- Ports: 3010->3000/tcp
- Connect: none
- Requirements: none
- Environment: `HOMEPAGE_ALLOWED_HOSTS=localhost:3010` (homepage)
- Credentials: unknown
- Volumes: `homepage_config->/app/config`
- Setup notes:
  - Open http://localhost:3010 for the dashboard. HOMEPAGE_ALLOWED_HOSTS must match the host and port used in the browser; update it if you change the mapping.
  - The image creates settings.yaml, services.yaml, widgets.yaml, bookmarks.yaml, docker.yaml, and proxmox.yaml in /app/config on first start.
  - Add links in services.yaml. Minimal sample: '- Media:' then '    - Jellyfin:' with '        href: http://localhost:8096' and '        description: Media server' (four spaces before the service name, eight before its keys).

### Beszel

Lightweight server monitoring hub with historical metrics and alerts

- Image: `henrygd/beszel:latest`
- Platform: `linux/amd64`
- Container name: `beszel`
- Documentation: https://beszel.dev
- Verification: `verified`; runtime test: `passed (app_version=0.21.2, windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/beszel.md)`
- Ports: 8091->8090/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `beszel_data->/beszel_data`
- Setup notes:
  - Open http://localhost:8091 and create the admin account on first visit; the account persists in beszel_data.
  - This template runs only the Beszel hub. Add an agent on each monitored host from the hub UI (Add System); no agent container is bundled, so there is no placeholder agent key.
  - The hub shows no systems until at least one agent connects.

### Scrutiny

Hard drive S.M.A.R.T. health monitoring with historical trends

- Image: `ghcr.io/analogj/scrutiny:master-omnibus`
- Platform: `linux/amd64`
- Container name: `scrutiny`
- Documentation: https://github.com/AnalogJ/scrutiny
- Verification: `partially_verified`; runtime test: `failed (app_version=dev-0.8.2 (master#c95b272), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/scrutiny.md, reason=WSLC has no block-device passthrough, so Scrutiny started and served the dashboard but could not see any disk. SMART monitoring could not be verified.)`
- Ports: 8087->8080/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `scrutiny_config->/opt/scrutiny/config`, `scrutiny_influx->/opt/scrutiny/influxdb`
- Setup notes:
  - Open http://localhost:8087 for the Scrutiny dashboard; the omnibus image runs both the API and InfluxDB.
  - Scrutiny needs a raw block device (for example /dev/sda) to read SMART data. WSLC does not expose host block devices, so the UI starts but lists no disks and cannot collect health data.
  - On a runtime with device passthrough, add the host disk as devices: ['/dev/sda:/dev/sda'], cap_add: ['SYS_RAWIO'], and a read-only /run/udev mount, then restart the container.

### Speedtest Tracker

Automated internet speed test history with dashboards and alerts

- Image: `lscr.io/linuxserver/speedtest-tracker:latest`
- Platform: `linux/amd64`
- Container name: `speedtest-tracker`
- Documentation: https://docs.speedtest-tracker.dev
- Verification: `verified`; runtime test: `passed (app_version=v1.15.3 (LinuxServer v1.15.3-ls186), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/speedtest-tracker.md)`
- Ports: 8088->80/tcp
- Connect: none
- Requirements: none
- Environment: `PUID=1000` (speedtest-tracker), `PGID=1000` (speedtest-tracker), `TZ=UTC` (speedtest-tracker), `APP_KEY=base64:replace-me` (speedtest-tracker), `APP_URL=http://localhost:8088` (speedtest-tracker)
- Credentials: `APP_KEY=base64:replace-me` (configured; insecure demo default)
- Volumes: `speedtest_config->/config`
- Setup notes:
  - Generate APP_KEY before starting with echo "base64:$(openssl rand -base64 32)" and replace base64:replace-me; the app will not boot with the placeholder.
  - APP_URL must match the URL used in the browser (http://localhost:8088 here); change it if you remap the host port or use another hostname.
  - The image serves HTTP on container port 80, so the host mapping is 8088:80 (upstream documents 8080:80). Host port 8088 avoids the shared 8080 port.
  - The first start creates the admin account admin@example.com with password password. Sign in and change the password immediately.
  - speedtest-tracker.APP_KEY is a literal demo credential from templates.yaml; replace it before non-demo use.

### Miniflux

Minimalist self-hosted RSS and Atom feed reader

- Image: `miniflux/miniflux:latest`
- Platform: `linux/amd64`
- Container name: `miniflux`
- Documentation: https://miniflux.app
- Verification: `verified`; runtime test: `passed (app_version=WinContainers in-app session (Wincontainer MCP), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/miniflux.md)`
- Ports: 18240->8080/tcp
- Connect: none
- Requirements: none
- Environment: `DATABASE_URL=postgres://miniflux:miniflux@db/miniflux?sslmode=disable` (miniflux), `RUN_MIGRATIONS=1` (miniflux), `CREATE_ADMIN=1` (miniflux), `ADMIN_USERNAME=admin` (miniflux), `ADMIN_PASSWORD=change-me` (miniflux), `POSTGRES_USER=miniflux` (db), `POSTGRES_PASSWORD=miniflux` (db), `POSTGRES_DB=miniflux` (db)
- Credentials: `ADMIN_USERNAME=admin` (configured; insecure demo default), `ADMIN_PASSWORD=change-me` (configured; insecure demo default), `POSTGRES_USER=miniflux` (configured; insecure demo default), `POSTGRES_PASSWORD=miniflux` (configured; insecure demo default)
- Volumes: `miniflux_db->/var/lib/postgresql/data`
- Setup notes:
  - Open http://localhost:18240 and sign in with admin / change-me; CREATE_ADMIN creates this account on the first start.
  - Change ADMIN_PASSWORD before exposing the instance. The demo password is stored in plain text in templates.yaml, and CREATE_ADMIN can be removed after the first start once users are managed in the UI.
  - Miniflux keeps feeds, entries, and accounts in the bundled PostgreSQL database (miniflux_db at /var/lib/postgresql/data); the app container itself is stateless.
  - RUN_MIGRATIONS=1 applies schema migrations on every start, and the app connects to the database service by its Compose name db. Keep both services on the same Compose network.
  - Host port 18240 maps to container port 8080 (HTTP). Miniflux refreshes feeds on its internal scheduler, so no separate cron container is needed.
  - miniflux.ADMIN_USERNAME is a literal demo credential from templates.yaml; replace it before non-demo use.
  - miniflux.ADMIN_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Linkwarden

Collaborative bookmark manager that preserves pages and screenshots

- Image: `ghcr.io/linkwarden/linkwarden:latest`
- Platform: `linux/amd64`
- Container name: `linkwarden`
- Documentation: https://linkwarden.app
- Verification: `verified`; runtime test: `passed (app_version=WinContainers in-app session (Wincontainer MCP), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/linkwarden.md)`
- Ports: 18241->3000/tcp
- Connect: none
- Requirements: none
- Environment: `NEXTAUTH_URL=http://localhost:18241` (linkwarden), `NEXTAUTH_SECRET=change-me` (linkwarden), `DATABASE_URL=postgresql://linkwarden:linkwarden@db:5432/linkwarden` (linkwarden), `POSTGRES_USER=linkwarden` (db), `POSTGRES_PASSWORD=linkwarden` (db), `POSTGRES_DB=linkwarden` (db)
- Credentials: `NEXTAUTH_SECRET=change-me` (configured; insecure demo default), `POSTGRES_USER=linkwarden` (configured; insecure demo default), `POSTGRES_PASSWORD=linkwarden` (configured; insecure demo default)
- Volumes: `linkwarden_data->/data`, `linkwarden_db->/var/lib/postgresql/data`
- Setup notes:
  - Open http://localhost:18241; the root page redirects to /login. Create the first account with Sign Up, since there is no preconfigured administrator.
  - Change NEXTAUTH_SECRET and the PostgreSQL password before exposing the instance. NEXTAUTH_URL must match the host URL used in the browser (http://localhost:18241 here).
  - Linkwarden stores accounts, links, and collections in PostgreSQL (linkwarden_db) and archived pages, previews, and screenshots in linkwarden_data, mounted at /data (archive files live under /data/data/archives).
  - This minimal stack omits Meilisearch. Bookmarking, archiving, and login work without it, but full-text search is limited; add a getmeili/meilisearch service and set MEILI_HOST and MEILI_MASTER_KEY to enable it.
  - The first start applies 100+ Prisma migrations and can take a minute before the login page responds. Host port 18241 maps to container port 3000 (HTTP).
  - linkwarden.NEXTAUTH_SECRET is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Authentik

Open-source identity provider for single sign-on, MFA, and access control

- Image: `ghcr.io/goauthentik/server:2026.11.0`
- Platform: `linux/amd64`
- Container name: `authentik`
- Documentation: https://goauthentik.io
- Verification: `verified`; runtime test: `passed (app_version=WinContainers in-app session (Wincontainer MCP), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/authentik.md)`
- Ports: 19000->9000/tcp, 19443->9443/tcp
- Connect: none
- Requirements: none
- Environment: `POSTGRES_DB=authentik` (postgresql), `POSTGRES_USER=authentik` (postgresql), `POSTGRES_PASSWORD=change-me-authentik-db` (postgresql), `AUTHENTIK_SECRET_KEY=change-me-authentik-secret-key-0123456789abcdefghijklmnopqrstuvwxyz` (server), `AUTHENTIK_POSTGRESQL__HOST=postgresql` (server), `AUTHENTIK_POSTGRESQL__NAME=authentik` (server), `AUTHENTIK_POSTGRESQL__USER=authentik` (server), `AUTHENTIK_POSTGRESQL__PASSWORD=change-me-authentik-db` (server), `AUTHENTIK_REDIS__HOST=redis` (server), `AUTHENTIK_STORAGE__MEDIA__FILE__PATH=/media` (server), `AUTHENTIK_SECRET_KEY=change-me-authentik-secret-key-0123456789abcdefghijklmnopqrstuvwxyz` (worker), `AUTHENTIK_POSTGRESQL__HOST=postgresql` (worker), `AUTHENTIK_POSTGRESQL__NAME=authentik` (worker), `AUTHENTIK_POSTGRESQL__USER=authentik` (worker), `AUTHENTIK_POSTGRESQL__PASSWORD=change-me-authentik-db` (worker), `AUTHENTIK_REDIS__HOST=redis` (worker), `AUTHENTIK_STORAGE__MEDIA__FILE__PATH=/media` (worker)
- Credentials: `POSTGRES_USER=authentik` (configured; insecure demo default), `POSTGRES_PASSWORD=change-me-authentik-db` (configured; insecure demo default), `AUTHENTIK_SECRET_KEY=change-me-authentik-secret-key-0123456789abcdefghijklmnopqrstuvwxyz` (configured; insecure demo default), `AUTHENTIK_POSTGRESQL__USER=authentik` (configured; insecure demo default), `AUTHENTIK_POSTGRESQL__PASSWORD=change-me-authentik-db` (configured; insecure demo default), `AUTHENTIK_SECRET_KEY=change-me-authentik-secret-key-0123456789abcdefghijklmnopqrstuvwxyz` (configured; insecure demo default), `AUTHENTIK_POSTGRESQL__USER=authentik` (configured; insecure demo default), `AUTHENTIK_POSTGRESQL__PASSWORD=change-me-authentik-db` (configured; insecure demo default)
- Volumes: `authentik_db->/var/lib/postgresql/data`, `authentik_redis->/data`, `authentik_media->/media`, `authentik_certs->/certs`, `authentik_media->/media`, `authentik_certs->/certs`
- Setup notes:
  - Open http://localhost:19000 for the initial setup. authentik prompts for an admin email, password, and base URL, then signs in as akadmin; there is no preconfigured admin password.
  - The bundled PostgreSQL and Redis services must be healthy before the server starts. The first start runs database migrations and can take several minutes on a cold machine.
  - AUTHENTIK_SECRET_KEY, AUTHENTIK_POSTGRESQL__PASSWORD, and POSTGRES_PASSWORD are literal demo values. Replace them before exposing authentik beyond localhost; changing the secret key invalidates active sessions.
  - Host ports 19000 and 19443 map to the container's HTTP 9000 and HTTPS 9443 listeners. The HTTPS listener presents an authentik self-signed certificate until a trusted certificate is configured.
  - AUTHENTIK_STORAGE__MEDIA__FILE__PATH=/media makes the authentik_media volume hold uploaded application and source icons; configuration itself lives in PostgreSQL. The worker runs without the Docker socket, so outposts must be deployed manually.
  - postgresql.POSTGRES_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - postgresql.POSTGRES_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - server.AUTHENTIK_SECRET_KEY is a literal demo credential from templates.yaml; replace it before non-demo use.
  - server.AUTHENTIK_POSTGRESQL__USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - server.AUTHENTIK_POSTGRESQL__PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - worker.AUTHENTIK_SECRET_KEY is a literal demo credential from templates.yaml; replace it before non-demo use.
  - worker.AUTHENTIK_POSTGRESQL__USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - worker.AUTHENTIK_POSTGRESQL__PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Nginx Proxy Manager

Web UI for managing Nginx reverse proxy hosts and Let's Encrypt certificates

- Image: `jc21/nginx-proxy-manager:latest`
- Platform: `linux/amd64`
- Container name: `nginx-proxy-manager`
- Documentation: https://nginxproxymanager.com
- Verification: `verified`; runtime test: `passed (app_version=WinContainers in-app session (Wincontainer MCP), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/nginx-proxy-manager.md)`
- Ports: 18180->80/tcp, 18181->81/tcp, 18443->443/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `npm_data->/data`, `npm_letsencrypt->/etc/letsencrypt`
- Setup notes:
  - Open http://localhost:18181 for the admin UI. A fresh npm_data volume shows a create-admin form instead of a login page; the account you save becomes the administrator. Upstream documents admin@example.com / changeme as the default for an existing database.
  - Host port 18180 serves HTTP 80 and shows the default NPM welcome page until a proxy host is created. Host port 18443 maps to HTTPS 443 and only serves traffic after a proxy host with a certificate exists; before that Nginx rejects TLS handshakes for localhost.
  - Proxy host configuration, users, and the SQLite database persist in npm_data. Certificates and Let's Encrypt state persist in npm_letsencrypt; back up both before upgrading.
  - Do not expose the admin UI on port 18181 without changing the admin password and restricting network access.

### wg-easy

WireGuard VPN server with a web UI for managing clients and configurations

- Image: `ghcr.io/wg-easy/wg-easy:latest`
- Platform: `linux/amd64`
- Container name: `wg-easy`
- Documentation: https://github.com/wg-easy/wg-easy
- Verification: `partially_verified`; runtime test: `failed (app_version=WinContainers in-app session (Wincontainer MCP), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/wg-easy.md, reason=The MCP run_container path cannot add NET_ADMIN or SYS_MODULE (CapAdd empty; ip link add wg0 returns Operation not permitted and /lib/modules is absent), so the container exits before the UI is reachable. Host port 51821 also falls inside this host's Windows excluded range 51776-51875; a retry on 15821 reached the same capability failure.)`
- Ports: 51821->51821/tcp, 51820->51820/udp
- Connect: localhost:51820 (udp, 51820)
- Requirements: none
- Environment: `WG_HOST=localhost` (wg-easy), `PASSWORD=change-me` (wg-easy)
- Credentials: `PASSWORD=change-me` (configured; insecure demo default)
- Volumes: `wg_data->/etc/wireguard`
- Setup notes:
  - Open http://localhost:51821 and sign in with PASSWORD (change-me). Set WG_HOST to a public hostname or IP before creating client configurations; localhost only works for clients on this machine.
  - The container requires NET_ADMIN and SYS_MODULE capabilities and net.ipv4.ip_forward=1. Runtimes that cannot grant these capabilities fail to create the WireGuard interface and the UI cannot serve working tunnels.
  - On some Windows hosts, host port 51821 falls inside a Hyper-V/WSL excluded port range. Change the host-side mapping (for example 18821:51821) if the container fails to bind.
  - Client keys and configurations persist in wg_data. UDP port 51820 must be reachable from VPN clients. The image's latest tag tracks the v14 line; v15 is a rewrite with a different setup flow.
  - wg-easy.PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Tautulli

Plex media server monitoring, analytics, and notification dashboard

- Image: `lscr.io/linuxserver/tautulli:latest`
- Platform: `linux/amd64`
- Container name: `tautulli`
- Documentation: https://tautulli.com
- Verification: `verified`; runtime test: `passed (app_version=v2.19.2-ls256 (LinuxServer build 2026-12-11), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/tautulli.md)`
- Ports: 18310->8181/tcp
- Connect: none
- Requirements: none
- Environment: `PUID=1000` (tautulli), `PGID=1000` (tautulli), `TZ=UTC` (tautulli)
- Credentials: unknown
- Volumes: `tautulli_config->/config`
- Setup notes:
  - Open http://localhost:18310 for the setup wizard login. On a new install Tautulli generates a one-time username and password and prints them to the container logs (look for the 'Setup wizard login' banner); sign in with those credentials and change them during setup.
  - Tautulli monitors an existing Plex Media Server. It needs the Plex server URL and token before it can show libraries, users, or playback statistics; no Plex server is bundled with this template, so the dashboard stays empty until the wizard is completed.
  - Configuration, the database, and generated credentials persist in the tautulli_config volume mounted at /config.

### Komga

Comic and manga library server with a web reader and OPDS access

- Image: `gotson/komga:latest`
- Platform: `linux/amd64`
- Container name: `komga`
- Documentation: https://komga.org
- Verification: `verified`; runtime test: `passed (app_version=v1.30.3-master, windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/komga.md)`
- Ports: 18311->25600/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `komga_config->/config`, `komga_library->/data`
- Setup notes:
  - Open http://localhost:18311. On the first visit the login page offers Create user account because the server has no users yet; create the first account there, then sign in.
  - Komga serves comics from library folders. Add a library in the UI and point it at /data, or place comic folders in the komga_library volume before scanning; the empty volume contains no comics.
  - Configuration and the database persist in komga_config, and the comic library persists in komga_library. Both volumes are required; removing them deletes the account and library data.

### Excalidraw

Virtual whiteboard for sketching hand-drawn diagrams and wireframes

- Image: `excalidraw/excalidraw:latest`
- Platform: `linux/amd64`
- Container name: `excalidraw`
- Documentation: https://excalidraw.com
- Verification: `verified`; runtime test: `passed (app_version=WinContainers in-app session (Wincontainer MCP), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/excalidraw.md)`
- Ports: 18270->80/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: unknown
- Setup notes:
  - Open http://localhost:18270 to use the whiteboard. Scenes are saved only in the browser's local storage; the container is stateless and does not persist drawings on the server.
  - Export scenes to .excalidraw files before clearing browser data. Live collaboration rooms, sharing, and Excalidraw+ features require a separate collaboration backend and are not configured here.
  - No authentication is configured. Use this template on a trusted local network only; do not publish host port 18270 to the internet.

### Grist

Spreadsheet-database hybrid with Python formulas and dashboards

- Image: `gristlabs/grist:latest`
- Platform: `linux/amd64`
- Container name: `grist`
- Documentation: https://getgrist.com
- Verification: `verified`; runtime test: `passed (app_version=WinContainers in-app session (Wincontainer MCP), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/grist.md)`
- Ports: 18271->8484/tcp
- Connect: none
- Requirements: none
- Environment: `GRIST_SESSION_SECRET=change-me` (grist), `GRIST_DEFAULT_EMAIL=admin@example.com` (grist)
- Credentials: `GRIST_SESSION_SECRET=change-me` (configured; insecure demo default)
- Volumes: `grist_data->/persist`
- Setup notes:
  - Open http://localhost:18271 and complete first-run setup. Grist prints a one-time boot key in the container logs; enter it, confirm admin@example.com, and finish the Quick setup wizard.
  - GRIST_SESSION_SECRET is a demo value and must be changed before exposing Grist. Documents and the home database persist in the grist_data volume mounted at /persist; removing the volume deletes all documents.
  - The official image is gristlabs/grist. The grist/grist repository named in issue #27 does not exist on Docker Hub, so the catalog uses the upstream image.
  - No authentication provider is configured by Compose; the setup wizard can leave the server open for local use or add SSO. Enable gVisor sandboxing in the wizard when available so Python formulas are isolated.
  - grist.GRIST_SESSION_SECRET is a literal demo credential from templates.yaml; replace it before non-demo use.

### Tunarr

IPTV channel generator that turns Plex, Jellyfin, Emby, or local media into live TV

- Image: `ghcr.io/chrisbenincasa/tunarr:latest`
- Platform: `linux/amd64`
- Container name: `tunarr`
- Documentation: https://github.com/chrisbenincasa/tunarr
- Verification: `verified`; runtime test: `passed (app_version=2026.11.3, windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/tunarr.md)`
- Ports: 18320->8000/tcp
- Connect: none
- Requirements: none
- Environment: `TZ=UTC` (tunarr)
- Credentials: unknown
- Volumes: `tunarr_data->/config`
- Setup notes:
  - Open http://localhost:18320; Tunarr redirects to the /web/welcome setup wizard. Its database, settings, and cache live under /config/tunarr in the tunarr_data volume.
  - Tunarr needs a media source (Plex, Jellyfin, Emby, or local folders) and a client. Add the M3U playlist (http://localhost:18320/api/channels.m3u) or the XMLTV guide (http://localhost:18320/api/xmltv.xml) to an IPTV client, or add Tunarr as an HDHomeRun tuner in Plex/Jellyfin/Emby.
  - No media source or tuner was available during the catalog test, so channel creation and playback were not exercised. Connect a library in the UI before creating channels.
  - Host port 18320 avoids the shared 8000 port used by other catalog templates.

### Recyclarr

Syncs TRaSH Guides quality profiles, custom formats, and naming rules into Sonarr and Radarr

- Image: `ghcr.io/recyclarr/recyclarr:9`
- Platform: `linux/amd64`
- Container name: `recyclarr`
- Documentation: https://recyclarr.dev
- Verification: `verified`; runtime test: `passed (app_version=v9.0.0, windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/recyclarr.md)`
- Ports: unknown
- Connect: none
- Requirements: none
- Environment: `TZ=UTC` (recyclarr), `RECYCLARR_API_KEY=change-me-recyclarr-api-key-000000` (recyclarr)
- Credentials: `RECYCLARR_API_KEY=change-me-recyclarr-api-key-000000` (configured; insecure demo default)
- Volumes: `recyclarr_config->/config`
- Setup notes:
  - Recyclarr v9 runs a small HTTP server inside the container but publishes no host ports; use docker exec recyclarr recyclarr <command> for CLI operations.
  - Create /config/recyclarr.yml (or generate one with recyclarr config create) and add your Sonarr/Radarr instances and API keys. Without it the server starts but has nothing to sync.
  - The upstream image has no latest tag; this template pins the major version tag 9. RECYCLARR_API_KEY must be at least 32 characters and the value here is an insecure demo placeholder.
  - A full sync requires reachable Sonarr and Radarr instances. Only the CLI help/version and server startup were verified in this catalog test.
  - recyclarr.RECYCLARR_API_KEY is a literal demo credential from templates.yaml; replace it before non-demo use.

### Maintainerr

Rule-based cleanup that removes unwatched media from Plex, Jellyfin, and the *arr stack

- Image: `ghcr.io/jorenn92/maintainerr:latest`
- Platform: `linux/amd64`
- Container name: `maintainerr`
- Documentation: https://github.com/jorenn92/maintainerr
- Verification: `verified`; runtime test: `passed (app_version=2.19 (jorenn92/maintainerr:latest, built 2025-08-17), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/maintainerr.md)`
- Ports: 18321->6246/tcp
- Connect: none
- Requirements: none
- Environment: `TZ=UTC` (maintainerr)
- Credentials: unknown
- Volumes: `maintainerr_data->/opt/data`
- Setup notes:
  - Open http://localhost:18321; first-run setup opens on the Plex settings page. Plex, Jellyfin, or Emby plus Radarr/Sonarr connections are required before rules can collect data.
  - The SQLite database and logs persist in maintainerr_data mounted at /opt/data. The image runs as the node user, so a bind-mount replacement must be writable by UID/GID 1000.
  - No Plex/Jellyfin server was available during the catalog test, so rule evaluation, collection cleanup, and *arr actions could not be exercised.
  - Host port 18321 avoids collisions with the other media templates; the container listens on 6246.

### Factorio

Dedicated Factorio game server with automatic world generation and RCON

- Image: `factoriotools/factorio:latest`
- Platform: `linux/amd64`
- Container name: `factorio`
- Documentation: https://factorio.com
- Verification: `verified`; runtime test: `passed (app_version=2.1.26, windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/factorio.md)`
- Ports: 34197->34197/udp, 27016->27015/tcp
- Connect: localhost:34197 (udp, 34197), localhost:27016 (tcp, 27015)
- Requirements: none
- Environment: `GENERATE_NEW_SAVE=true` (factorio), `SAVE_NAME=WinContainers` (factorio), `UPDATE_MODS_ON_START=false` (factorio)
- Credentials: unknown
- Volumes: `factorio_data->/factorio`
- Setup notes:
  - The first start generates WinContainers.zip in /factorio/saves and takes about a minute; wait for the log line 'Hosting game at IP ADDR:({0.0.0.0:34197})' before connecting.
  - Join on UDP 34197. TCP 27016 maps to the container RCON port 27015 because host port 27015 is reserved by another catalog template; RCON is optional and its password is generated in /factorio/config/rconpw.
  - GENERATE_NEW_SAVE=true creates the named save only when it does not exist; later starts load WinContainers.zip. UPDATE_MODS_ON_START=false avoids the Factorio.com credentials requirement for mod updates.
  - The server is not publicly listed and needs no Factorio.com token for a private game. Saves, mods, and server settings persist in factorio_data.

### Terraria

Dedicated Terraria game server (TShock) with a generated world

- Image: `ryshe/terraria:latest`
- Platform: `linux/amd64`
- Container name: `terraria`
- Documentation: https://terraria.org
- Verification: `verified`; runtime test: `passed (app_version=TShock 6.2.1.0 / Terraria 1.4.5.8, windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/terraria.md)`
- Ports: 17777->7777/tcp
- Connect: localhost:17777 (tcp, 7777)
- Requirements: none
- Environment: `WORLD_FILENAME=WinContainers.wld` (terraria), `WORLD_SIZE=2` (terraria), `PASSWORD=change-me` (terraria)
- Credentials: `PASSWORD=change-me` (configured; insecure demo default)
- Volumes: `terraria_data->/root/.local/share/Terraria/Worlds`
- Setup notes:
  - The ryshe/terraria bootstrap reads WORLD_FILENAME but not WORLD_SIZE or PASSWORD. The -autocreate 2 command creates a medium world named WinContainers.wld on the first start and loads that world on later starts.
  - First start runs full world generation and prints generation progress; wait for 'Listening on port 7777' and 'Server started' (several minutes for a medium world).
  - Join by IP on TCP 17777 (container port 7777). This template publishes the TCP game port only; open UDP 7777 as well if your network or client requires it.
  - PASSWORD=change-me is not applied by the current image, so the server starts without a join password. After the first start, set Settings.ServerPassword in /root/.local/share/Terraria/Worlds/config.json and restart, or change it in-game.
  - The first TShock administrator is created with the one-time code in setup-code.txt (also printed in the logs): join the server and run /setup <code>. The world, config.json, whitelist, and TShock database persist in terraria_data.
  - terraria.PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### RomM

Self-hosted ROM manager and browser-based retro game player

- Image: `rommapp/romm:latest`
- Platform: `linux/amd64`
- Container name: `romm`
- Documentation: https://romm.app
- Verification: `verified`; runtime test: `passed (app_version=5.5.2, windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/romm.md)`
- Ports: 18300->8080/tcp
- Connect: none
- Requirements: none
- Environment: `DB_HOST=db` (romm), `DB_NAME=romm` (romm), `DB_USER=romm` (romm), `DB_PASSWD=romm` (romm), `REDIS_HOST=redis` (romm), `MARIADB_ROOT_PASSWORD=romm` (db), `MARIADB_DATABASE=romm` (db), `MARIADB_USER=romm` (db), `MARIADB_PASSWORD=romm` (db)
- Credentials: `DB_USER=romm` (configured; insecure demo default), `DB_PASSWD=romm` (configured; insecure demo default), `MARIADB_ROOT_PASSWORD=romm` (configured; insecure demo default), `MARIADB_USER=romm` (configured; insecure demo default), `MARIADB_PASSWORD=romm` (configured; insecure demo default)
- Volumes: `romm_library->/romm/library`, `romm_assets->/romm/assets`, `romm_config->/romm/config`, `romm_db->/var/lib/mysql`
- Setup notes:
  - Open http://localhost:18300. On first start RomM runs a three-step setup wizard: choose the library folder layout, create the first administrator account, then review metadata providers. The first account created is always an admin.
  - Place legally obtained ROM files in the romm_library volume under roms/{platform}/{game}, then run Scan library in the UI. This template does not include, download, or endorse any ROMs; users must supply their own.
  - DB_USER/DB_PASSWD and both MariaDB passwords are demo values. Change them before exposing the container or reusing the database.
  - ROMM_AUTH_SECRET_KEY is not set, so RomM generates a random session secret at each start. Accounts, settings, and the library persist in MariaDB and the named volumes, but you must sign in again after a restart.
  - The bundled Redis service handles caching and background jobs; RomM's embedded Valkey stays disabled while REDIS_HOST is set.
  - Cover art and fetched resources live under /romm/resources and are not mapped to a named volume by this template, so they may need to be regenerated if the container is recreated.
  - romm.DB_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - romm.DB_PASSWD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MARIADB_ROOT_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MARIADB_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MARIADB_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Sunshine

Moonlight-compatible game streaming host with a web UI for pairing and configuration

- Image: `lizardbyte/sunshine:latest-ubuntu-24.04`
- Platform: `linux/amd64`
- Container name: `sunshine`
- Documentation: https://github.com/LizardByte/Sunshine
- Verification: `verified`; runtime test: `passed (app_version=2026.1211.42514, windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/sunshine.md, reason=Web UI, first-run credential setup, and restart persistence verified. Streaming and Moonlight pairing were not tested: no GPU/display and no Moonlight client are available.)`
- Ports: 14790->47990/tcp, 47984-47989:47984-47989->?/tcp, 48010->48010/tcp, 47998-48000:47998-48000->?/udp
- Connect: localhost:14790 (tcp, 47990)
- Requirements: none
- Environment: `PUID=1000` (sunshine), `PGID=1000` (sunshine), `TZ=UTC` (sunshine)
- Credentials: unknown
- Volumes: `sunshine_config->/config`
- Setup notes:
  - Open https://localhost:14790 and accept the self-signed certificate. Sunshine serves its web UI over TLS on container port 47990; plain http://localhost:14790 returns an empty response.
  - On the first visit, create the Sunshine web UI username and password. They persist in the sunshine_config volume (sunshine_state.json and the credentials directory); the container logs still show the internal UI address as https://localhost:47990.
  - The web UI is for configuration and Moonlight pairing only. Real streaming also needs GPU/display access, and this template publishes 47984-47989/tcp, 48010/tcp, and 47998-48000/udp in addition to the 14790->47990 UI mapping.
  - For production, run Sunshine with host networking and give the container access to the host GPU and display (for example --device /dev/dri plus a graphical session on Linux). The Moonlight client must be able to reach the host over the LAN or a VPN. WSLC/Windows GPU and display passthrough is not guaranteed, so the web UI can work while streaming remains unavailable.
  - Moonlight pairing: add the Sunshine host in Moonlight, enter the PIN shown by Moonlight on the Sunshine web UI PIN page, and approve the pairing. Pairing, game launch, and video streaming were not tested here because no GPU/display or Moonlight client was available.
  - Upstream retired the bare lizardbyte/sunshine:latest tag in v0.18.0; tags combine version and OS, so this template uses latest-ubuntu-24.04. Pin a release tag if you need reproducible builds.

### Lancache

LAN-party game download cache for Steam, Epic, and other CDN content

- Image: `lancachenet/monolithic:latest`
- Platform: `linux/amd64`
- Container name: `lancache`
- Documentation: https://lancache.net
- Verification: `verified`; runtime test: `passed (app_version=WinContainers in-app session (Wincontainer MCP), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/lancache.md)`
- Ports: 18190->80/tcp, 18444->443/tcp, 15353->53/tcp, 15353->53/udp
- Connect: localhost:15353 (udp, 53)
- Requirements: none
- Environment: `CACHE_DOMAIN=lancache.local` (lancache), `CACHE_IP=host.docker.internal` (lancache), `CACHE_DISK_SIZE=1000g` (lancache), `CACHE_DOMAIN=lancache.local` (dns), `CACHE_IP=host.docker.internal` (dns), `DNS_BIND_IP=0.0.0.0` (dns), `UPSTREAM_DNS=1.1.1.1` (dns), `USE_GENERIC_CACHE=true` (dns), `LANCACHE_IP=192.168.1.10` (dns)
- Credentials: unknown
- Volumes: `lancache_data->/data/cache`
- Setup notes:
  - Lancache has no browser UI or login. The cache service is published on http://localhost:18190 and https://localhost:18444; GET /lancache-heartbeat returns HTTP 204 when the cache is ready. Host port 18443 is reserved for Nginx Proxy Manager. A plain GET / returns HTTP 508 by design, because the cache proxies game-CDN host names and has no default site.
  - LANCACHE_IP must be this Windows host's LAN IPv4 address; 192.168.1.10 is a placeholder. The DNS service advertises that address for known game CDNs, so replace it before pointing LAN clients at the cache. A host name such as host.docker.internal is rejected because BIND needs an IP address.
  - The cache needs at least 1 TB of free disk. CACHE_DISK_SIZE=1000g caps the cache at 1 TB and the service prunes least-recently-used content; place lancache_data on a dedicated SSD or other large volume, not on the Windows system drive.
  - Real clients request game content on HTTP port 80 and HTTPS port 443, but this test-safe template publishes 18190 and 18444. Add a port forward from 80/443 to 18190/18444, or remap the published ports, before using the cache on a LAN. DNS returns only the IP address, not a port.
  - Set the router or DHCP server to hand out only this host as the DNS server; if clients keep a second DNS server they can bypass the cache. Run ipconfig /flushdns or reboot the clients after the change.
  - CACHE_DOMAIN=lancache.local and CACHE_IP=host.docker.internal are the requested documented settings but are not read by the current images. The DNS service actually needs USE_GENERIC_CACHE=true plus LANCACHE_IP; its internal zone remains cache.lancache.net.
  - The issue named ghcr.io/lancachenet/monolithic and ghcr.io/lancachenet/lancache-dns, but those GHCR packages deny anonymous pulls. This template uses the project's official Docker Hub images, lancachenet/monolithic and lancachenet/lancache-dns.

### Red-DiscordBot

Extensible self-hosted Discord bot with a modular cog system

- Image: `phasecorex/red-discordbot:latest`
- Platform: `linux/amd64`
- Container name: `red-discordbot`
- Documentation: https://docs.discord.red
- Verification: `partially_verified`; runtime test: `failed (app_version=Red-DiscordBot 3.5.25 (phasecorex/red-discordbot:latest), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/red-discordbot.md, reason=The placeholder token is rejected with 'The provided token doesn't look a valid Discord bot token' and the container exits 1; it requires a real Discord bot token.)`
- Ports: unknown
- Connect: none
- Requirements: none
- Environment: `TOKEN=replace-with-your-bot-token` (redbot), `PREFIX=!` (redbot), `OWNER_ID=0` (redbot), `OWNER=0` (redbot)
- Credentials: `TOKEN=replace-with-your-bot-token` (configured; insecure demo default)
- Volumes: `redbot_data->/data`
- Setup notes:
  - Replace TOKEN with a real bot token from the Discord Developer Portal before starting; replace-with-your-bot-token is invalid and the container exits with code 1. The log says: The provided token doesn't look a valid Discord bot token.
  - The PhasecoreX image reads OWNER, not OWNER_ID, for owner access. This template carries both as placeholder 0; set OWNER to your numeric Discord user ID and change PREFIX if you do not want the ! prefix.
  - The first start creates a Python virtual environment in redbot_data and installs the latest Red-DiscordBot from PyPI, so it needs internet access and can take several minutes.
  - Open the invite URL printed in the container logs to add the bot to a Discord server. Accounts, cogs, and configuration persist in redbot_data mounted at /data.
  - The image checks PyPI and updates Red-DiscordBot on every restart; set REDBOT_VERSION to pin a release. No host port is published and there is no web UI.
  - redbot.TOKEN is a literal demo credential from templates.yaml; replace it before non-demo use.

### Actual Budget

Privacy-focused envelope budgeting and personal finance app

- Image: `actualbudget/actual-server:latest`
- Platform: `linux/amd64`
- Container name: `actual-budget`
- Documentation: https://actualbudget.org
- Verification: `verified`; runtime test: `passed (app_version=WinContainers in-app session (Wincontainer MCP); Actual Server v26.12.0, windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/actual-budget.md)`
- Ports: 5006->5006/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `actual_data->/data`
- Setup notes:
  - On first visit, open http://localhost:5006 and set the server password on the bootstrap screen. There is no default password; set it before exposing the port.
  - After signing in, create or import a budget. Budgets are stored in actual_data (server-files and user-files under /data); back up the volume.
  - The server password and sessions live in account.sqlite under server-files; deleting the volume loses access and budget data.

### HomeBox

Home inventory and asset organization system

- Image: `ghcr.io/sysadminsmedia/homebox:latest`
- Platform: `linux/amd64`
- Container name: `homebox`
- Documentation: https://homebox.software
- Verification: `partially_verified`; runtime test: `failed (app_version=WinContainers in-app session (Wincontainer MCP); HomeBox v0.27.1, windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/homebox.md, reason=Login and registration pages rendered, but account creation, login, and restart persistence were not verified before the test environment restarted. The image also exits at startup unless the mandatory HBOX_AUTH_API_KEY_PEPPER is set.)`
- Ports: 7745->7745/tcp
- Connect: none
- Requirements: none
- Environment: `HBOX_OPTIONS_ALLOW_REGISTRATION=true` (homebox), `HBOX_AUTH_API_KEY_PEPPER=demo-homebox-pepper-change-me-0123456789abcdef` (homebox)
- Credentials: `HBOX_AUTH_API_KEY_PEPPER=demo-homebox-pepper-change-me-0123456789abcdef` (configured; insecure demo default)
- Volumes: `homebox_data->/data`
- Setup notes:
  - Open http://localhost:7745 and click Register to create the first account. Registration is enabled by HBOX_OPTIONS_ALLOW_REGISTRATION; disable it after registering.
  - HBOX_AUTH_API_KEY_PEPPER is a literal demo value required by HomeBox 0.26 and later. Replace it with a random 32+ character secret before real use; changing it invalidates issued API keys.
  - Inventory data, photos, and attachments are stored in homebox_data under /data.
  - HomeBox 0.27.1 logs a non-fatal 'Failed to set theme' console error on a fresh browser profile; the login and registration pages still render.
  - homebox.HBOX_AUTH_API_KEY_PEPPER is a literal demo credential from templates.yaml; replace it before non-demo use.

### SFTPGo

Full-featured SFTP, HTTP/S, FTP/S, and WebDAV file transfer server

- Image: `drakkan/sftpgo:latest`
- Platform: `linux/amd64`
- Container name: `sftpgo`
- Documentation: https://sftpgo.com
- Verification: `partially_verified`; runtime test: `failed (app_version=WinContainers in-app session (Wincontainer MCP), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/sftpgo.md, reason=First-run setup page and admin login verified, and SFTP port 2022 was reachable. Browser automation disconnected before a screenshot/snapshot could be captured, and restart persistence was not run before the test stack was removed.)`
- Ports: 18250->8080/tcp, 2022->2022/tcp
- Connect: none
- Requirements: none
- Environment: `SFTPGO_HTTPD__BINDINGS__0__PORT=8080` (sftpgo)
- Credentials: unknown
- Volumes: `sftpgo_data->/srv/sftpgo`, `sftpgo_home->/var/lib/sftpgo`
- Setup notes:
  - Open http://localhost:18250 for the web admin. The first run redirects to /web/admin/setup and asks you to create the first administrator; this image ships no default admin credentials.
  - The embedded SQLite database and SSH host keys persist in sftpgo_home (/var/lib/sftpgo); uploaded files and backups use sftpgo_data (/srv/sftpgo).
  - SFTP clients connect to host port 2022; the web admin and REST API use host port 18250.
  - The web UI and API are served over plain HTTP by default. Put TLS in front of port 18250 before exposing the service beyond this machine, and change any demo administrator password.

### Kopia

Encrypted backup and snapshot server with a web UI

- Image: `kopia/kopia:latest`
- Platform: `linux/amd64`
- Container name: `kopia`
- Documentation: https://kopia.io
- Verification: `partially_verified`; runtime test: `failed (app_version=WinContainers in-app session (Wincontainer MCP), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/kopia.md, reason=UI and Basic-auth login verified on host port 15151 because Windows excluded the assigned 51515 (51509-51608), and the command was tested as `server start` for Kopia 0.23.1. Exact 51515 access and restart persistence were not verified.)`
- Ports: 51515->51515/tcp
- Connect: none
- Requirements: none
- Environment: unknown
- Credentials: unknown
- Volumes: `kopia_config->/app/config`, `kopia_cache->/app/cache`, `kopia_logs->/app/logs`
- Setup notes:
  - Open http://localhost:51515. The server UI uses HTTP Basic authentication with the configured server credentials; admin / change-me is an insecure demo default.
  - Kopia 0.23.1 requires the `server start` subcommand; plain `server` exits without starting the HTTP server.
  - The server runs with --insecure, so the UI and API use plain HTTP. Terminate TLS in a reverse proxy before non-local use.
  - Repository connection settings persist in kopia_config (/app/config); cache and logs use kopia_cache (/app/cache) and kopia_logs (/app/logs).
  - If WinContainers reports WSAEACCES for host port 51515, the port falls inside a Windows/Hyper-V excluded port range; remap the host side to a free port.

### Restic REST Server

REST API backend for restic backups

- Image: `restic/rest-server:latest`
- Platform: `linux/amd64`
- Container name: `restic-rest`
- Documentation: https://github.com/restic/rest-server
- Verification: `partially_verified`; runtime test: `failed (app_version=WinContainers in-app session (Wincontainer MCP), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/restic-rest.md, reason=Repository init, backup, restore and restic check passed, and /demo/config returned HTTP 200. Restart persistence was not run before the test stack was removed.)`
- Ports: 18251->8000/tcp
- Connect: none
- Requirements: none
- Environment: `OPTIONS=--no-auth` (rest-server)
- Credentials: unknown
- Volumes: `restic_data->/data`
- Setup notes:
  - GET http://localhost:18251/ returns 405 because rest-server has no root page; use a repository path such as http://localhost:18251/<repo>/.
  - OPTIONS=--no-auth disables authentication for this demo, so anyone who can reach port 18251 can read and write every repository. Enable htpasswd authentication before exposing it.
  - Initialize a repository with `restic init -r rest:http://localhost:18251/<repo>/` and use the same URL as RESTIC_REPOSITORY for backup and restore.
  - Repository data persists in restic_data mounted at /data.

### Counter-Strike 2

Dedicated Counter-Strike 2 server with SteamCMD updates and SourceTV support

- Image: `joedwards32/cs2:latest`
- Platform: `linux/amd64`
- Container name: `cs2`
- Documentation: https://developer.valvesoftware.com/wiki/Counter-Strike_2
- Verification: `partially_verified`; runtime test: `failed (app_version=1.42.0.1 (server build 2000952), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/cs2.md, reason=requires SRCDS_TOKEN: the image and map loaded, but Steam game server login failed with the placeholder token, so the server was not publicly joinable.)`
- Ports: 27015->27015/tcp, 27015->27015/udp, 27020->27020/udp
- Connect: localhost:27015 (tcp, 27015), localhost:27015 (udp, 27015), localhost:27020 (udp, 27020)
- Requirements: none
- Environment: `SRCDS_TOKEN=replace-with-steam-game-server-token` (cs2), `CS2_SERVERNAME=WinContainers` (cs2), `CS2_PORT=27015` (cs2), `CS2_RCONPW=change-me` (cs2)
- Credentials: `SRCDS_TOKEN=replace-with-steam-game-server-token` (configured; insecure demo default)
- Volumes: `cs2_data->/home/steam/cs2-dedicated`
- Setup notes:
  - Create a Steam Game Server Login Token (GSLT) at https://steamcommunity.com/dev/managegameservers with App ID 730, then replace the SRCDS_TOKEN placeholder before starting. Without a valid token the image still loads a map, but Steam authentication fails and the server is not publicly joinable.
  - The first start downloads about 71 GB into cs2_data and needs roughly 60 GB of free disk space; later starts reuse the volume and apply updates.
  - Connect on 27015/tcp and 27015/udp. SourceTV uses 27020/udp and is disabled until TV_ENABLE=1. Change CS2_RCONPW before exposing the server.
  - UDP 27015 is also the Palworld template's optional Steam query port. CS2 keeps the upstream-native game port, so do not run CS2 and Palworld at the same time with their default mappings; stop one before starting the other.
  - cs2.SRCDS_TOKEN is a literal demo credential from templates.yaml; replace it before non-demo use.

### 7 Days to Die

Dedicated 7 Days to Die server with LinuxGSM management and backup support

- Image: `vinanrra/7dtd-server:latest`
- Platform: `linux/amd64`
- Container name: `7dtd`
- Documentation: https://7daystodie.com
- Verification: `verified`; runtime test: `passed (app_version=V 3.5.0 (b16), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/7dtd.md)`
- Ports: 26900->26900/tcp, 26900->26900/udp, 26901->26901/udp, 26902->26902/udp, 26903->26903/udp
- Connect: localhost:26900 (tcp, 26900), localhost:26900 (udp, 26900), localhost:26901 (udp, 26901), localhost:26902 (udp, 26902), localhost:26903 (udp, 26903)
- Requirements: none
- Environment: `START_MODE=1` (game), `VERSION=stable` (game), `PUID=1000` (game), `PGID=1000` (game), `TimeZone=UTC` (game)
- Credentials: unknown
- Volumes: `7dtd_data->/home/sdtdserver/.local/share/7DaysToDie`
- Setup notes:
  - The first start downloads the LinuxGSM-managed server (about 17 GB in the test) and generates the Navezgane world; wait for 'StartGame done' before joining.
  - Join on 26900/tcp and 26900/udp. Ports 26901 and 26902/udp are the additional game and Steam query ports; 26903/udp is published to complete the documented 26900-26903 range.
  - World saves persist in 7dtd_data mounted at /home/sdtdserver/.local/share/7DaysToDie. The image does not read a SAVE_NAME variable; the default world is Navezgane/MyGame. Edit /home/sdtdserver/serverfiles/sdtdserver.xml (GameWorld and WorldGenSeed) to change it.
  - PUID and PGID default to 1000. Match them to the owner of the data volume when using a bind mount, and allow up to two minutes for the world to save on stop.

### Project Zomboid

Dedicated Project Zomboid server with SteamCMD updates and Workshop mod support

- Image: `zicstardust/project-zomboid-dedicated-server:latest`
- Platform: `linux/amd64`
- Container name: `zomboid`
- Documentation: https://projectzomboid.com
- Verification: `verified`; runtime test: `passed (app_version=42.22.2, windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/project-zomboid.md)`
- Ports: 16261->16261/udp, 16262->16262/udp
- Connect: localhost:16261 (udp, 16261), localhost:16262 (udp, 16262)
- Requirements: none
- Environment: `SERVER_NAME=WinContainers` (zomboid), `ADMIN_PASSWORD=change-me` (zomboid), `MAX_RAM=4g` (zomboid)
- Credentials: `ADMIN_PASSWORD=change-me` (configured; insecure demo default)
- Volumes: `zomboid_data->/data`
- Setup notes:
  - The image downloads the Project Zomboid dedicated server (about 7.2 GB) through SteamCMD on first start; wait for '*** SERVER STARTED ****' and 'LuaNet: Initialization [DONE]'.
  - Join on UDP 16261; UDP 16262 is the direct RakNet connection port. RCON 27015/tcp is intentionally not published.
  - SERVER_NAME names the save and configuration file (WinContainers.ini). Change ADMIN_PASSWORD before use; saves and configuration persist in zomboid_data mounted at /data.
  - This template uses the maintained zicstardust image because renegademaster/zomboid-dedicated-server has not been updated since 2024.
  - zomboid.ADMIN_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### ComfyUI

Node-based Stable Diffusion and generative image workflow UI

- Image: `ghcr.io/ai-dock/comfyui:latest-cpu`
- Platform: `linux/amd64`
- Container name: `comfyui`
- Documentation: https://github.com/comfyanonymous/ComfyUI
- Verification: `verified`; runtime test: `passed (app_version=ComfyUI frontend 1.2.47 / backend v0.2.2 (revision 2652), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/comfyui.md)`
- Ports: 18330->8188/tcp
- Connect: none
- Requirements: none
- Environment: `WEB_ENABLE_AUTH=false` (comfyui), `WORKSPACE=/workspace/` (comfyui)
- Credentials: unknown
- Volumes: `comfyui_data->/workspace`
- Setup notes:
  - Open http://localhost:18330 for the ComfyUI canvas. The template uses the CPU image (ghcr.io/ai-dock/comfyui:latest-cpu); the default :latest tag is CUDA-only and exits without an NVIDIA driver.
  - WEB_ENABLE_AUTH is disabled because the ai-dock login portal is served on port 1111, which is not published. The port binds to localhost only; do not expose it to a network without an authenticated reverse proxy.
  - WORKSPACE=/workspace/ is required. Without it the image keeps ComfyUI in the container layer, so models and workflows are lost when the container is recreated. After the first start /opt/ComfyUI is symlinked to /workspace/ComfyUI.
  - No models are bundled. Download checkpoints into /workspace/ComfyUI/models/checkpoints (SD 1.5 is roughly 2-7 GB, SDXL roughly 6.5 GB, FLUX roughly 12-24 GB) with ComfyUI-Manager or a downloader. The template does not download any model.
  - CPU generation works but is slow, often minutes per image. For NVIDIA acceleration switch the image to ghcr.io/ai-dock/comfyui:latest and expose the GPU/runtime as documented by ai-dock; AMD users can try latest-rocm.
  - On first load the browser may log 404s for /api/userdata/workflows/.index.json until the first workflow is saved; the UI still loads normally.

### faster-whisper

Local speech-to-text service for Whisper models over the Wyoming protocol

- Image: `lscr.io/linuxserver/faster-whisper:latest`
- Platform: `linux/amd64`
- Container name: `faster-whisper`
- Documentation: https://github.com/SYSTRAN/faster-whisper
- Verification: `verified`; runtime test: `passed (app_version=LinuxServer v3.12.0-ls23 / wyoming-faster-whisper 1.12.0 (faster-whisper 1.2.1), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/faster-whisper.md)`
- Ports: 18331->10300/tcp
- Connect: none
- Requirements: none
- Environment: `PUID=1000` (faster-whisper), `PGID=1000` (faster-whisper), `TZ=UTC` (faster-whisper), `WHISPER_MODEL=base-int8` (faster-whisper), `WHISPER_BEAM=1` (faster-whisper), `WHISPER_LANG=en` (faster-whisper)
- Credentials: unknown
- Volumes: `whisper_data->/config`
- Setup notes:
  - Port 10300 is the Wyoming protocol, not HTTP; http://localhost:18331 will not serve a web page. Add it as a Wyoming integration in Home Assistant at this host and port, or use a Wyoming client.
  - WHISPER_MODEL=base-int8 downloads about 80 MB on first start and stores it in whisper_data. Change it to another faster-whisper model if needed; startup waits for the download before announcing the model.
  - The image runs CPU inference by default. For NVIDIA acceleration use the :gpu tag and the NVIDIA container runtime; this template does not request GPU access.
  - There is no authentication on the Wyoming port; keep it on a trusted local network.
  - The LinuxServer image is a Wyoming faster-whisper server, not an HTTP transcription webservice. It does not expose a browser UI.
  - Transcription was not exercised in the catalog test because no audio sample was submitted; the service was verified by its Wyoming describe response for model base-int8.

### LiteLLM

OpenAI-compatible gateway for routing and managing multiple LLM providers

- Image: `ghcr.io/berriai/litellm:main-latest`
- Platform: `linux/amd64`
- Container name: `litellm`
- Documentation: https://docs.litellm.ai
- Verification: `verified`; runtime test: `passed (app_version=v1.115.0-dev.1 (main-latest), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/litellm.md)`
- Ports: 18332->4000/tcp
- Connect: none
- Requirements: none
- Environment: `LITELLM_MASTER_KEY=sk-change-me` (litellm)
- Credentials: `LITELLM_MASTER_KEY=sk-change-me` (configured; insecure demo default)
- Volumes: `litellm_config->/app/config`
- Setup notes:
  - Open http://localhost:18332/ for the built-in API reference. /health/liveliness returns 200; /v1/models returns an empty list until a model is configured.
  - LITELLM_MASTER_KEY=sk-change-me is a demo key. Replace it before use; clients send it as Authorization: Bearer <key>.
  - No provider keys or models are configured. Add a config file at /app/config/config.yaml and add the command ["--config", "/app/config/config.yaml"], or set provider keys and configure models. Provider keys such as OPENAI_API_KEY are required.
  - Without a database the Admin UI at /ui/ cannot log in and /health can return 500 because no model health checks are configured; the OpenAI-compatible proxy and /v1/models still work. Add DATABASE_URL and a Postgres service to use the UI.
  - The image runs as UID 65532. Mount a read-only config file into /app/config rather than expecting the container to write there.
  - No real model proxying was tested; the test only confirmed the gateway process and its HTTP endpoints.
  - litellm.LITELLM_MASTER_KEY is a literal demo credential from templates.yaml; replace it before non-demo use.

### Flowise

Visual low-code builder for LLM agents, chatflows, and assistants

- Image: `flowiseai/flowise:latest`
- Platform: `linux/amd64`
- Container name: `flowise`
- Documentation: https://flowiseai.com
- Verification: `verified`; runtime test: `passed (app_version=3.1.2, windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/flowise.md)`
- Ports: 18333->3000/tcp
- Connect: none
- Requirements: none
- Environment: `DATABASE_TYPE=postgres` (flowise), `DATABASE_HOST=flowise-db` (flowise), `DATABASE_PORT=5432` (flowise), `DATABASE_NAME=flowise` (flowise), `DATABASE_USER=flowise` (flowise), `DATABASE_PASSWORD=change-me` (flowise), `POSTGRES_DB=flowise` (flowise-db), `POSTGRES_USER=flowise` (flowise-db), `POSTGRES_PASSWORD=change-me` (flowise-db)
- Credentials: `DATABASE_USER=flowise` (configured; insecure demo default), `DATABASE_PASSWORD=change-me` (configured; insecure demo default), `POSTGRES_USER=flowise` (configured; insecure demo default), `POSTGRES_PASSWORD=change-me` (configured; insecure demo default)
- Volumes: `flowise_data->/home/node`, `flowise_db->/var/lib/postgresql/data`
- Setup notes:
  - Open http://localhost:18333 and create the first administrator account on the setup screen. Flowise 3.x ignores the legacy FLOWISE_USERNAME and FLOWISE_PASSWORD variables, so this template does not set them.
  - The stack bundles PostgreSQL because the latest Flowise image crashes at startup with SQLite (TypeError: this.db.exec is not a function). Do not remove flowise-db or the DATABASE_* variables.
  - The web container runs as the node user (UID 1000). The named volume is mounted at /home/node, not /root/.flowise, because /home/node/.flowise is not pre-created in the image and a fresh named volume at that path would be root-owned. Flowise data lives in /home/node/.flowise.
  - DATABASE_PASSWORD and POSTGRES_PASSWORD are demo values; change both together. The database stores flows, credentials, and accounts.
  - Flowise displays a sunset notice in the UI; the project is winding down. No LLM provider credentials are configured, so flows that call a model need credentials added in the UI.
  - Keep both flowise_data and flowise_db for a full restore.
  - flowise.DATABASE_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - flowise.DATABASE_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - flowise-db.POSTGRES_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - flowise-db.POSTGRES_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### ARK: Survival Evolved

Dedicated ARK Survival Evolved server installed and managed with arkmanager

- Image: `hermsi/ark-server:latest`
- Platform: `linux/amd64`
- Container name: `ark`
- Documentation: https://github.com/Hermsi1337/docker-ark-server
- Verification: `verified`; runtime test: `passed (app_version=ARK: Survival Evolved v361.7 (Steam build 21241282), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/ark.md)`
- Ports: 7777->7777/udp, 7778->7778/udp, 27015->27015/udp
- Connect: localhost:7777 (udp, 7777), localhost:7778 (udp, 7778), localhost:27015 (udp, 27015)
- Requirements: none
- Environment: `SESSION_NAME=WinContainers` (ark), `SERVER_PASSWORD=change-me` (ark), `ADMIN_PASSWORD=change-me-admin` (ark), `MAX_PLAYERS=8` (ark)
- Credentials: `SERVER_PASSWORD=change-me` (configured; insecure demo default), `ADMIN_PASSWORD=change-me-admin` (configured; insecure demo default)
- Volumes: `ark_data->/app`
- Setup notes:
  - ARK: Survival Evolved needs 15-20 GB of free RAM and 50 GB or more of free disk. The first start downloads the complete dedicated server (about 23 GB in the catalog test) through SteamCMD and took about 21 minutes to reach an online world; allow 10-30+ minutes. Check `arkmanager status @main` for `Server online: Yes` before joining.
  - This image runs ARK: Survival Evolved (ASE) only. ARK: Survival Ascended (ASA) uses different server software and is not supported by hermsi/ark-server.
  - Join on UDP 7777. UDP 7778 is the raw socket port (game port + 1) and UDP 27015 is the Steam server-list query port. RCON 27020/tcp exists in the image but is not published by this template.
  - SERVER_PASSWORD=change-me and ADMIN_PASSWORD=change-me-admin are insecure demo values; change both before exposing the server. MAX_PLAYERS is set to 8.
  - Use the named volume ark_data mounted at /app rather than a Windows bind mount: upstream warns that a SteamCMD install on a Windows-managed filesystem is extremely slow or can hang.
  - Server files, saves, arkmanager configuration, and the Game.ini/GameUserSettings.ini symlinks persist in ark_data.
  - UDP 27015 is also used by the CS2 and Palworld templates. Do not run ARK together with either of them on the default mappings.
  - If the host has less free RAM than the documented minimum, stop other containers first; otherwise the Linux OOM killer can terminate the server during installation or world load.
  - ark.SERVER_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - ark.ADMIN_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Rust

Dedicated Rust game server with web RCON and automatic SteamCMD updates

- Image: `didstopia/rust-server:latest`
- Platform: `linux/amd64`
- Container name: `rust`
- Documentation: https://github.com/didstopia/rust-server
- Verification: `verified`; runtime test: `passed (app_version=Rust release#131693-fea648 (App 258550), windows_build=10.0.26340 (Windows 11 26H2), docker_version=wslc 3.0.5.0, tested_at=2026-12-11, evidence_url=docs/evidence/rust.md)`
- Ports: 28015->28015/udp, 28016->28016/tcp
- Connect: localhost:28015 (udp, 28015), localhost:28016 (tcp, 28016)
- Requirements: none
- Environment: `RUST_SERVER_NAME=WinContainers` (rust), `RUST_SERVER_SEED=12345` (rust), `RUST_RCON_PASSWORD=change-me` (rust), `RUST_SERVER_WORLDSIZE=3000` (rust)
- Credentials: `RUST_RCON_PASSWORD=change-me` (configured; insecure demo default)
- Volumes: `rust_data->/steamcmd/rust`
- Setup notes:
  - Rust needs 8-16 GB of RAM and roughly 15 GB or more of free disk for the server install, map saves, logs, and update staging. The first start downloads the dedicated server through SteamCMD and generates the 3000-size map; it can take 10+ minutes and longer on a slow disk or network.
  - Join on UDP 28015. TCP 28016 is the web RCON interface; RUST_RCON_PASSWORD=change-me is an insecure demo default, so change it before exposing the port.
  - RUST_SERVER_SEED=12345 and RUST_SERVER_WORLDSIZE=3000 define the procedural map. An existing save keeps its original map; change the seed only for a new save.
  - Server binaries, saves, and logs persist in rust_data mounted at /steamcmd/rust. Back up the volume for a full restore.
  - The image checks SteamCMD for updates on every start (RUST_START_MODE=0). Set RUST_START_MODE=2 to skip the update check after the first install.
  - The container runs as a non-root user and writes to the named volume; do not point the volume at a read-only or permission-restricted host path.
  - rust.RUST_RCON_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
