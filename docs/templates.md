# Container Templates

Generated from `templates.metadata.yaml` by `tools/validate_templates_metadata.py`.

Catalog entries: **65**

Unknown values are explicit. `partially_verified` means the record was derived from the catalog and checked for structural consistency, but the container was not started in a runtime.

Credentials shown here are local/demo values from the template. Change them before exposing a container beyond a trusted development machine.

## AI Interface

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Open WebUI | `ghcr.io/open-webui/open-webui:main` | http://localhost:3000 | partially_verified |

## Analytics

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Matomo | `matomo:latest` | http://localhost:8080 | partially_verified |

## Audio Media

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Audiobookshelf | `ghcr.io/advplyr/audiobookshelf:latest` | http://localhost:8080 | partially_verified |

## Automation

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| n8n | `n8nio/n8n:latest` | http://localhost:5678 | partially_verified |
| Node-RED | `nodered/node-red:latest` | http://localhost:1880 | partially_verified |

## Backup

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Duplicati | `lscr.io/linuxserver/duplicati:latest` | http://localhost:8200 | partially_verified |

## CMS

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| WordPress | `wordpress:latest` | http://localhost:8080 | partially_verified |
| Ghost | `ghost:5-alpine` | http://localhost:2368 | partially_verified |

## Dashboard

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Homer | `b4bz/homer:latest` | http://localhost:8082 | partially_verified |
| Heimdall | `linuxserver/heimdall:latest` | http://localhost:8083 | partially_verified |

## Databases

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| PostgreSQL | `postgres:16` | 5432->5432/tcp | partially_verified |
| MySQL | `mysql:8` | 3306->3306/tcp | partially_verified |
| MariaDB | `mariadb:lts` | 3307->3306/tcp | partially_verified |
| Redis | `redis:latest` | 6379->6379/tcp | partially_verified |
| MongoDB | `mongo:7` | 27017->27017/tcp | partially_verified |

## Development

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Code-Server | `lscr.io/linuxserver/code-server:latest` | http://localhost:8443 | partially_verified |

## Documents

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Paperless-ngx | `ghcr.io/paperless-ngx/paperless-ngx:latest` | http://localhost:8000 | partially_verified |
| Stirling-PDF | `stirlingtools/stirling-pdf:latest` | http://localhost:8080 | partially_verified |

## Downloads

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| qBittorrent | `lscr.io/linuxserver/qbittorrent:latest` | http://localhost:8080 | partially_verified |
| SABnzbd | `lscr.io/linuxserver/sabnzbd:latest` | http://localhost:8080 | partially_verified |

## E-books

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Calibre-Web | `lscr.io/linuxserver/calibre-web:latest` | http://localhost:8083 | partially_verified |

## File Management

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| File Browser | `filebrowser/filebrowser:latest` | http://localhost:8080 | partially_verified |

## File Sync

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Syncthing | `syncthing/syncthing:latest` | 8384->8384/tcp, 22000->22000/tcp | partially_verified |

## Finance

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Firefly III | `fireflyiii/core:latest` | http://localhost:8080 | partially_verified |

## Games

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Minecraft Server | `itzg/minecraft-server:latest` | 25565->25565/tcp | partially_verified |

## Git

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Gitea | `gitea/gitea:latest` | http://localhost:3000 | partially_verified |
| Forgejo | `codeberg.org/forgejo/forgejo:latest` | http://localhost:3000 | partially_verified |

## Home

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Home Assistant | `ghcr.io/home-assistant/home-assistant:stable` | http://localhost:8123 | partially_verified |

## Home Automation

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Homebridge | `homebridge/homebridge:latest` | http://localhost:8581 | partially_verified |

## IoT

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Zigbee2MQTT | `koenkk/zigbee2mqtt:latest` | http://localhost:8080 | partially_verified |

## IoT Messaging

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Eclipse Mosquitto | `eclipse-mosquitto:2` | 1883->1883/tcp | partially_verified |

## Local AI

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Ollama | `ollama/ollama:latest` | 11434->11434/tcp | partially_verified |

## Management

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Portainer | `portainer/portainer-ce:latest` | http://localhost:9000 | partially_verified |
| Watchtower | `containrrr/watchtower:latest` | unknown | partially_verified |
| Dozzle | `amir20/dozzle:latest` | http://localhost:8081 | partially_verified |

## Media

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Jellyfin | `jellyfin/jellyfin:latest` | http://localhost:8096 | partially_verified |
| Plex | `plexinc/pms-docker:latest` | http://localhost:32400 | partially_verified |

## Media Automation

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Sonarr | `lscr.io/linuxserver/sonarr:latest` | http://localhost:8989 | partially_verified |
| Radarr | `lscr.io/linuxserver/radarr:latest` | 7878->7878/tcp | partially_verified |
| Prowlarr | `lscr.io/linuxserver/prowlarr:latest` | http://localhost:9696 | partially_verified |

## Media Discovery

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Jellyseerr | `fallenbagel/jellyseerr:latest` | http://localhost:5055 | partially_verified |

## Message Broker

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| RabbitMQ | `rabbitmq:4-management` | 5672->5672/tcp, 15672->15672/tcp | partially_verified |

## Monitoring

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Grafana | `grafana/grafana:latest` | http://localhost:3000 | partially_verified |
| Prometheus | `prom/prometheus:latest` | http://localhost:9090 | partially_verified |
| Uptime Kuma | `louislam/uptime-kuma:latest` | http://localhost:3001 | partially_verified |
| Netdata | `netdata/netdata:latest` | http://localhost:19999 | partially_verified |

## Music

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Navidrome | `deluan/navidrome:latest` | http://localhost:4533 | partially_verified |

## Networking

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Pi-hole | `pihole/pihole:latest` | http://localhost:8085 | partially_verified |
| AdGuard Home | `adguard/adguardhome:latest` | http://localhost:8086 | partially_verified |
| Traefik | `traefik:latest` | http://localhost:443, http://localhost:80, http://localhost:8080 | partially_verified |

## Notes

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Memos | `ghcr.io/usememos/memos:stable` | http://localhost:5230 | partially_verified |

## Notifications

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| ntfy | `binwiederhier/ntfy:latest` | http://localhost:8080 | partially_verified |
| Gotify | `gotify/server:latest` | http://localhost:8080 | partially_verified |

## Object Storage

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| MinIO | `quay.io/minio/minio:latest` | http://localhost:9000 | partially_verified |

## Photo Management

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| PhotoPrism | `photoprism/photoprism:latest` | http://localhost:2342 | partially_verified |

## Productivity

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Nextcloud | `nextcloud:latest` | http://localhost:8080 | partially_verified |
| Vaultwarden | `vaultwarden/server:latest` | http://localhost:8084 | partially_verified |

## Recipes

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Mealie | `ghcr.io/mealie-recipes/mealie:latest` | http://localhost:9000 | partially_verified |

## Search

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| SearXNG | `searxng/searxng:latest` | http://localhost:8080 | partially_verified |

## Tasks

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Vikunja | `vikunja/vikunja:latest` | http://localhost:3456 | partially_verified |

## VPN Control Plane

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Headscale | `headscale/headscale:latest` | http://localhost:8080 | partially_verified |

## Web

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| Nginx | `nginx:latest` | http://localhost:8080 | partially_verified |
| Apache HTTP Server | `httpd:latest` | http://localhost:8080 | partially_verified |
| Caddy | `caddy:latest` | http://localhost:8080 | partially_verified |

## Wiki

| Template | Image | Access | Verification |
| --- | --- | --- | --- |
| BookStack | `lscr.io/linuxserver/bookstack:latest` | http://localhost:6875 | partially_verified |

## Per-template notes

Each entry below preserves configured environment, credentials, volumes, setup notes, and documentation links from metadata.

### Nginx

High-performance static web server and reverse proxy

- Image: `nginx:latest`
- Container name: `nginx-web`
- Documentation: https://nginx.org
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8080->80/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: unknown
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Apache HTTP Server

Popular open-source web server

- Image: `httpd:latest`
- Container name: `apache-web`
- Documentation: https://httpd.apache.org
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8080->80/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: unknown
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Caddy

Automatic HTTPS web server

- Image: `caddy:latest`
- Container name: `caddy-web`
- Documentation: https://caddyserver.com
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8080->80/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `./Caddyfile->/etc/caddy/Caddyfile`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### PostgreSQL

Advanced open-source relational database

- Image: `postgres:16`
- Container name: `postgres`
- Documentation: https://postgresql.org
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 5432->5432/tcp
- Environment: `POSTGRES_PASSWORD=postgres` (db)
- Credentials: `POSTGRES_PASSWORD=postgres` (configured; insecure demo default)
- Volumes: `pg_data->/var/lib/postgresql/data`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - db.POSTGRES_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### MySQL

Popular open-source relational database

- Image: `mysql:8`
- Container name: `mysql`
- Documentation: https://mysql.com
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 3306->3306/tcp
- Environment: `MYSQL_ROOT_PASSWORD=root` (db), `MYSQL_DATABASE=app` (db)
- Credentials: `MYSQL_ROOT_PASSWORD=root` (configured; insecure demo default)
- Volumes: `mysql_data->/var/lib/mysql`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - db.MYSQL_ROOT_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### MariaDB

Community-developed MySQL-compatible database

- Image: `mariadb:lts`
- Container name: `mariadb`
- Documentation: https://mariadb.org
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 3307->3306/tcp
- Environment: `MYSQL_ROOT_PASSWORD=root` (db), `MYSQL_DATABASE=app` (db)
- Credentials: `MYSQL_ROOT_PASSWORD=root` (configured; insecure demo default)
- Volumes: `mariadb_data->/var/lib/mysql`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - db.MYSQL_ROOT_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Redis

In-memory data structure store, cache, and message broker

- Image: `redis:latest`
- Container name: `redis`
- Documentation: https://redis.io
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 6379->6379/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: unknown
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### MongoDB

Document-oriented NoSQL database

- Image: `mongo:7`
- Container name: `mongo`
- Documentation: https://mongodb.com
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 27017->27017/tcp
- Environment: `MONGO_INITDB_ROOT_USERNAME=admin` (db), `MONGO_INITDB_ROOT_PASSWORD=password` (db)
- Credentials: `MONGO_INITDB_ROOT_USERNAME=admin` (configured; insecure demo default), `MONGO_INITDB_ROOT_PASSWORD=password` (configured; insecure demo default)
- Volumes: `mongo_data->/data/db`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - db.MONGO_INITDB_ROOT_USERNAME is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MONGO_INITDB_ROOT_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Portainer

Lightweight container management UI

- Image: `portainer/portainer-ce:latest`
- Container name: `portainer`
- Documentation: https://portainer.io
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 9000->9000/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `/var/run/docker.sock->/var/run/docker.sock`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - portainer mounts a host path (/var/run/docker.sock); review host-data and privilege exposure before use.

### Watchtower

Automatically update running containers

- Image: `containrrr/watchtower:latest`
- Container name: `watchtower`
- Documentation: https://containrrr.dev/watchtower
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: unknown
- Environment: unknown
- Credentials: unknown
- Volumes: `/var/run/docker.sock->/var/run/docker.sock`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - watchtower mounts a host path (/var/run/docker.sock); review host-data and privilege exposure before use.

### Dozzle

Realtime log viewer for containers

- Image: `amir20/dozzle:latest`
- Container name: `dozzle`
- Documentation: https://dozzle.dev
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8081->8080/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `/var/run/docker.sock->/var/run/docker.sock`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - dozzle mounts a host path (/var/run/docker.sock); review host-data and privilege exposure before use.

### Home Assistant

Open-source home automation platform

- Image: `ghcr.io/home-assistant/home-assistant:stable`
- Container name: `homeassistant`
- Documentation: https://home-assistant.io
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8123->8123/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `./config->/config`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### n8n

Workflow automation with visual editor

- Image: `n8nio/n8n:latest`
- Container name: `n8n`
- Documentation: https://n8n.io
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 5678->5678/tcp
- Environment: `N8N_HOST=localhost` (n8n), `N8N_PORT=5678` (n8n)
- Credentials: unknown
- Volumes: `n8n_data->/home/node/.n8n`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Node-RED

Low-code programming for event-driven applications

- Image: `nodered/node-red:latest`
- Container name: `nodered`
- Documentation: https://nodered.org
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 1880->1880/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `nodered_data->/data`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Homer

Simple static homepage for your server

- Image: `b4bz/homer:latest`
- Container name: `homer`
- Documentation: https://github.com/bastienwirtz/homer
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8082->8080/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `./config->/www/assets`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Heimdall

Application dashboard for your homelab

- Image: `linuxserver/heimdall:latest`
- Container name: `heimdall`
- Documentation: https://heimdall.site
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8083->80/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `heimdall_config->/config`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Jellyfin

Free media server for streaming

- Image: `jellyfin/jellyfin:latest`
- Container name: `jellyfin`
- Documentation: https://jellyfin.org
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8096->8096/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `jellyfin_config->/config`, `/path/to/media->/media`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - jellyfin mounts a host path (/path/to/media); review host-data and privilege exposure before use.

### Plex

Stream your media collection anywhere

- Image: `plexinc/pms-docker:latest`
- Container name: `plex`
- Documentation: https://plex.tv
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 32400->32400/tcp
- Environment: `TZ=UTC` (plex)
- Credentials: unknown
- Volumes: `plex_config->/config`, `/path/to/media->/data`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - plex mounts a host path (/path/to/media); review host-data and privilege exposure before use.

### Grafana

Analytics and monitoring dashboards

- Image: `grafana/grafana:latest`
- Container name: `grafana`
- Documentation: https://grafana.com
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 3000->3000/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `grafana_data->/var/lib/grafana`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Prometheus

Metrics collection and alerting toolkit

- Image: `prom/prometheus:latest`
- Container name: `prometheus`
- Documentation: https://prometheus.io
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 9090->9090/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `./prometheus.yml->/etc/prometheus/prometheus.yml`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Uptime Kuma

Self-hosted uptime monitoring

- Image: `louislam/uptime-kuma:latest`
- Container name: `uptime-kuma`
- Documentation: https://github.com/louislam/uptime-kuma
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 3001->3001/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `uptime_kuma_data->/app/data`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Nextcloud

Self-hosted file sync and share platform

- Image: `nextcloud:latest`
- Container name: `nextcloud`
- Documentation: https://nextcloud.com
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8080->80/tcp
- Environment: `MYSQL_HOST=db` (nextcloud), `MYSQL_DATABASE=nextcloud` (nextcloud), `MYSQL_USER=nextcloud` (nextcloud), `MYSQL_PASSWORD=nextcloud` (nextcloud)
- Credentials: `MYSQL_USER=nextcloud` (configured; insecure demo default), `MYSQL_PASSWORD=nextcloud` (configured; insecure demo default)
- Volumes: `nextcloud_data->/var/www/html`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - nextcloud.MYSQL_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - nextcloud.MYSQL_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Vaultwarden

Lightweight Bitwarden-compatible password manager

- Image: `vaultwarden/server:latest`
- Container name: `vaultwarden`
- Documentation: https://github.com/dani-garcia/vaultwarden
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8084->80/tcp
- Environment: `SIGNUPS_ALLOWED=true` (vaultwarden)
- Credentials: unknown
- Volumes: `vaultwarden_data->/data`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Pi-hole

Network-wide ad blocking and DNS sinkhole

- Image: `pihole/pihole:latest`
- Container name: `pihole`
- Documentation: https://pi-hole.net
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 53->53/tcp, 53->53/udp, 8085->80/tcp
- Environment: `TZ=UTC` (pihole), `WEBPASSWORD=admin` (pihole)
- Credentials: `WEBPASSWORD=admin` (configured; insecure demo default)
- Volumes: `pihole_config->/etc/pihole`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - pihole.WEBPASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### AdGuard Home

Network-wide ad and tracker blocking DNS server

- Image: `adguard/adguardhome:latest`
- Container name: `adguard`
- Documentation: https://adguard.com/adguard-home
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 53->53/tcp, 53->53/udp, 8086->80/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `adguard_data->/opt/adguardhome/work`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Gitea

Lightweight self-hosted Git service

- Image: `gitea/gitea:latest`
- Container name: `gitea`
- Documentation: https://about.gitea.com
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 3000->3000/tcp, 2222->22/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `gitea_data->/data`, `/etc/timezone->/etc/timezone`, `/etc/localtime->/etc/localtime`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - server mounts a host path (/etc/timezone); review host-data and privilege exposure before use.
  - server mounts a host path (/etc/localtime); review host-data and privilege exposure before use.

### WordPress

Open-source CMS and blogging platform

- Image: `wordpress:latest`
- Container name: `wordpress`
- Documentation: https://wordpress.org
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8080->80/tcp
- Environment: `WORDPRESS_DB_HOST=db` (wordpress), `WORDPRESS_DB_USER=wordpress` (wordpress), `WORDPRESS_DB_PASSWORD=wordpress` (wordpress), `WORDPRESS_DB_NAME=wordpress` (wordpress), `MYSQL_DATABASE=wordpress` (db), `MYSQL_USER=wordpress` (db), `MYSQL_PASSWORD=wordpress` (db), `MYSQL_RANDOM_ROOT_PASSWORD=1` (db)
- Credentials: `WORDPRESS_DB_USER=wordpress` (configured; insecure demo default), `WORDPRESS_DB_PASSWORD=wordpress` (configured; insecure demo default), `MYSQL_USER=wordpress` (configured; insecure demo default), `MYSQL_PASSWORD=wordpress` (configured; insecure demo default), `MYSQL_RANDOM_ROOT_PASSWORD=1` (configured; insecure demo default)
- Volumes: `wordpress_data->/var/www/html`, `wp_db->/var/lib/mysql`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - wordpress.WORDPRESS_DB_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - wordpress.WORDPRESS_DB_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MYSQL_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MYSQL_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MYSQL_RANDOM_ROOT_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Ghost

Modern publishing platform for newsletters and content

- Image: `ghost:5-alpine`
- Container name: `ghost`
- Documentation: https://ghost.org
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 2368->2368/tcp
- Environment: `database__client=mysql` (ghost), `database__connection__host=db` (ghost), `database__connection__user=root` (ghost), `database__connection__password=example` (ghost), `database__connection__database=ghost` (ghost), `url=http://localhost:2368` (ghost), `MYSQL_ROOT_PASSWORD=example` (db)
- Credentials: `database__connection__user=root` (configured; insecure demo default), `database__connection__password=example` (configured; insecure demo default), `MYSQL_ROOT_PASSWORD=example` (configured; insecure demo default)
- Volumes: `ghost_data->/var/lib/ghost/content`, `ghost_db->/var/lib/mysql`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - ghost.database__connection__user is a literal demo credential from templates.yaml; replace it before non-demo use.
  - ghost.database__connection__password is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MYSQL_ROOT_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Matomo

Privacy-friendly web analytics platform

- Image: `matomo:latest`
- Container name: `matomo`
- Documentation: https://matomo.org
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8080->80/tcp
- Environment: `MATOMO_DATABASE_HOST=db` (matomo), `MATOMO_DATABASE_ADAPTER=pdo_mysql` (matomo), `MATOMO_DATABASE_TABLES_PREFIX=matomo_` (matomo), `MATOMO_DATABASE_USERNAME=matomo` (matomo), `MATOMO_DATABASE_PASSWORD=matomo` (matomo), `MATOMO_DATABASE_DBNAME=matomo` (matomo), `MYSQL_DATABASE=matomo` (db), `MYSQL_USER=matomo` (db), `MYSQL_PASSWORD=matomo` (db), `MYSQL_ROOT_PASSWORD=root` (db)
- Credentials: `MATOMO_DATABASE_USERNAME=matomo` (configured; insecure demo default), `MATOMO_DATABASE_PASSWORD=matomo` (configured; insecure demo default), `MYSQL_USER=matomo` (configured; insecure demo default), `MYSQL_PASSWORD=matomo` (configured; insecure demo default), `MYSQL_ROOT_PASSWORD=root` (configured; insecure demo default)
- Volumes: `matomo_data->/var/www/html`, `matomo_db->/var/lib/mysql`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - matomo.MATOMO_DATABASE_USERNAME is a literal demo credential from templates.yaml; replace it before non-demo use.
  - matomo.MATOMO_DATABASE_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MYSQL_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MYSQL_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MYSQL_ROOT_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Firefly III

Self-hosted personal finance manager

- Image: `fireflyiii/core:latest`
- Container name: `firefly`
- Documentation: https://firefly-iii.org
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8080->8080/tcp
- Environment: `APP_ENV=production` (firefly), `APP_DEBUG=false` (firefly), `APP_KEY=SomeRandomStringOf32CharsExactly` (firefly), `APP_URL=http://localhost:8080` (firefly), `DB_CONNECTION=pgsql` (firefly), `DB_HOST=db` (firefly), `DB_PORT=5432` (firefly), `DB_DATABASE=firefly` (firefly), `DB_USERNAME=firefly` (firefly), `DB_PASSWORD=firefly_pass` (firefly), `POSTGRES_DB=firefly` (db), `POSTGRES_USER=firefly` (db), `POSTGRES_PASSWORD=firefly_pass` (db)
- Credentials: `APP_KEY=SomeRandomStringOf32CharsExactly` (configured; insecure demo default), `DB_USERNAME=firefly` (configured; insecure demo default), `DB_PASSWORD=firefly_pass` (configured; insecure demo default), `POSTGRES_USER=firefly` (configured; insecure demo default), `POSTGRES_PASSWORD=firefly_pass` (configured; insecure demo default)
- Volumes: `firefly_upload->/var/www/html/storage/upload`, `firefly_db->/var/lib/postgresql/data`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - firefly.APP_KEY is a literal demo credential from templates.yaml; replace it before non-demo use.
  - firefly.DB_USERNAME is a literal demo credential from templates.yaml; replace it before non-demo use.
  - firefly.DB_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Code-Server

VS Code in the browser

- Image: `lscr.io/linuxserver/code-server:latest`
- Container name: `code-server`
- Documentation: https://coder.com
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8443->8443/tcp
- Environment: `PUID=1000` (code-server), `PGID=1000` (code-server), `TZ=UTC` (code-server), `PASSWORD=password` (code-server), `SUDO_PASSWORD=password` (code-server), `DEFAULT_WORKSPACE=/config/workspace` (code-server)
- Credentials: `PASSWORD=password` (configured; insecure demo default), `SUDO_PASSWORD=password` (configured; insecure demo default)
- Volumes: `code_server_config->/config`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - code-server.PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - code-server.SUDO_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Sonarr

TV show download automation and library manager

- Image: `lscr.io/linuxserver/sonarr:latest`
- Container name: `sonarr`
- Documentation: https://sonarr.tv
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8989->8989/tcp
- Environment: `PUID=1000` (sonarr), `PGID=1000` (sonarr), `TZ=UTC` (sonarr)
- Credentials: unknown
- Volumes: `sonarr_config->/config`, `/path/to/data->/data`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - sonarr mounts a host path (/path/to/data); review host-data and privilege exposure before use.

### Radarr

Movie download automation and library manager

- Image: `lscr.io/linuxserver/radarr:latest`
- Container name: `radarr`
- Documentation: https://radarr.video
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 7878->7878/tcp
- Environment: `PUID=1000` (radarr), `PGID=1000` (radarr), `TZ=UTC` (radarr)
- Credentials: unknown
- Volumes: `radarr_config->/config`, `/path/to/data->/data`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - radarr mounts a host path (/path/to/data); review host-data and privilege exposure before use.

### Prowlarr

Centralized indexer manager for media automation

- Image: `lscr.io/linuxserver/prowlarr:latest`
- Container name: `prowlarr`
- Documentation: https://prowlarr.com
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 9696->9696/tcp
- Environment: `PUID=1000` (prowlarr), `PGID=1000` (prowlarr), `TZ=UTC` (prowlarr)
- Credentials: unknown
- Volumes: `prowlarr_config->/config`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Navidrome

Open-source music server and streamer

- Image: `deluan/navidrome:latest`
- Container name: `navidrome`
- Documentation: https://navidrome.org
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 4533->4533/tcp
- Environment: `ND_SCANSCHEDULE=1h` (navidrome), `ND_LOGLEVEL=info` (navidrome)
- Credentials: unknown
- Volumes: `navidrome_data->/data`, `/path/to/music->/music`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - navidrome mounts a host path (/path/to/music); review host-data and privilege exposure before use.

### PhotoPrism

AI-powered photo management application

- Image: `photoprism/photoprism:latest`
- Container name: `photoprism`
- Documentation: https://photoprism.app
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 2342->2342/tcp
- Environment: `PHOTOPRISM_ADMIN_PASSWORD=admin` (photoprism), `PHOTOPRISM_DATABASE_DRIVER=mysql` (photoprism), `PHOTOPRISM_DATABASE_SERVER=db:4001` (photoprism), `PHOTOPRISM_DATABASE_NAME=photoprism` (photoprism), `PHOTOPRISM_DATABASE_USER=photoprism` (photoprism), `PHOTOPRISM_DATABASE_PASSWORD=photoprism` (photoprism), `MYSQL_ROOT_PASSWORD=root` (db), `MYSQL_DATABASE=photoprism` (db), `MYSQL_USER=photoprism` (db), `MYSQL_PASSWORD=photoprism` (db)
- Credentials: `PHOTOPRISM_ADMIN_PASSWORD=admin` (configured; insecure demo default), `PHOTOPRISM_DATABASE_USER=photoprism` (configured; insecure demo default), `PHOTOPRISM_DATABASE_PASSWORD=photoprism` (configured; insecure demo default), `MYSQL_ROOT_PASSWORD=root` (configured; insecure demo default), `MYSQL_USER=photoprism` (configured; insecure demo default), `MYSQL_PASSWORD=photoprism` (configured; insecure demo default)
- Volumes: `photoprism_data->/photoprism/storage`, `/path/to/photos->/photoprism/originals`, `photoprism_db->/var/lib/mysql`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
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
- Container name: `bookstack`
- Documentation: https://bookstackapp.com
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 6875->80/tcp
- Environment: `PUID=1000` (bookstack), `PGID=1000` (bookstack), `TZ=UTC` (bookstack), `APP_URL=http://localhost:6875` (bookstack), `DB_HOST=db` (bookstack), `DB_USER=bookstack` (bookstack), `DB_PASS=bookstack` (bookstack), `DB_DATABASE=bookstack` (bookstack), `MYSQL_ROOT_PASSWORD=root` (db), `MYSQL_DATABASE=bookstack` (db), `MYSQL_USER=bookstack` (db), `MYSQL_PASSWORD=bookstack` (db)
- Credentials: `DB_USER=bookstack` (configured; insecure demo default), `DB_PASS=bookstack` (configured; insecure demo default), `MYSQL_ROOT_PASSWORD=root` (configured; insecure demo default), `MYSQL_USER=bookstack` (configured; insecure demo default), `MYSQL_PASSWORD=bookstack` (configured; insecure demo default)
- Volumes: `bookstack_data->/config`, `bookstack_db->/var/lib/mysql`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - bookstack.DB_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - bookstack.DB_PASS is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MYSQL_ROOT_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MYSQL_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.MYSQL_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Minecraft Server

Java Edition Minecraft game server

- Image: `itzg/minecraft-server:latest`
- Container name: `minecraft`
- Documentation: https://minecraft.net
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 25565->25565/tcp
- Environment: `EULA=TRUE` (minecraft), `TYPE=VANILLA` (minecraft), `VERSION=LATEST` (minecraft), `MEMORY=2G` (minecraft)
- Credentials: unknown
- Volumes: `minecraft_data->/data`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Traefik

Cloud-native reverse proxy and load balancer

- Image: `traefik:latest`
- Container name: `traefik`
- Documentation: https://traefik.io
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 80->80/tcp, 443->443/tcp, 8080->8080/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `/var/run/docker.sock->/var/run/docker.sock`, `traefik_config->/etc/traefik`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - traefik mounts a host path (/var/run/docker.sock); review host-data and privilege exposure before use.

### Netdata

Real-time server monitoring and dashboards

- Image: `netdata/netdata:latest`
- Container name: `netdata`
- Documentation: https://netdata.cloud
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 19999->19999/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `/etc/passwd->/host/etc/passwd`, `/etc/group->/host/etc/group`, `/proc->/host/proc`, `/sys->/host/sys`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - netdata mounts a host path (/etc/passwd); review host-data and privilege exposure before use.
  - netdata mounts a host path (/etc/group); review host-data and privilege exposure before use.
  - netdata mounts a host path (/proc); review host-data and privilege exposure before use.
  - netdata mounts a host path (/sys); review host-data and privilege exposure before use.

### Forgejo

Lightweight self-hosted Git service

- Image: `codeberg.org/forgejo/forgejo:latest`
- Container name: `forgejo`
- Documentation: https://forgejo.org
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 3000->3000/tcp, 2222->22/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `forgejo_data->/data`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Syncthing

Continuous peer-to-peer file synchronization

- Image: `syncthing/syncthing:latest`
- Container name: `syncthing`
- Documentation: https://syncthing.net
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8384->8384/tcp, 22000->22000/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `syncthing_data->/var/syncthing`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### File Browser

Web-based file management interface

- Image: `filebrowser/filebrowser:latest`
- Container name: `filebrowser`
- Documentation: https://filebrowser.org
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8080->80/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `filebrowser_data->/srv`, `filebrowser_database->/database`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Paperless-ngx

Document management with OCR and full-text search

- Image: `ghcr.io/paperless-ngx/paperless-ngx:latest`
- Container name: `paperless`
- Documentation: https://docs.paperless-ngx.com
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8000->8000/tcp
- Environment: `PAPERLESS_REDIS=redis://broker:6379` (paperless), `PAPERLESS_DBHOST=db` (paperless), `PAPERLESS_URL=http://localhost:8000` (paperless), `POSTGRES_DB=paperless` (db), `POSTGRES_USER=paperless` (db), `POSTGRES_PASSWORD=paperless` (db)
- Credentials: `POSTGRES_USER=paperless` (configured; insecure demo default), `POSTGRES_PASSWORD=paperless` (configured; insecure demo default)
- Volumes: `paperless_data->/usr/src/paperless/data`, `paperless_media->/usr/src/paperless/media`, `paperless_db->/var/lib/postgresql/data`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - db.POSTGRES_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - db.POSTGRES_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### Stirling-PDF

Self-hosted PDF editing and conversion toolkit

- Image: `stirlingtools/stirling-pdf:latest`
- Container name: `stirling-pdf`
- Documentation: https://stirlingpdf.com
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8080->8080/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `stirling_data->/configs`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Mealie

Self-hosted recipe manager and meal planner

- Image: `ghcr.io/mealie-recipes/mealie:latest`
- Container name: `mealie`
- Documentation: https://mealie.io
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 9000->9000/tcp
- Environment: `ALLOW_SIGNUP=false` (mealie), `TZ=UTC` (mealie)
- Credentials: unknown
- Volumes: `mealie_data->/app/data`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Vikunja

Open-source task and project management platform

- Image: `vikunja/vikunja:latest`
- Container name: `vikunja`
- Documentation: https://vikunja.io
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 3456->3456/tcp
- Environment: `VIKUNJA_SERVICE_PUBLICURL=http://localhost:3456` (vikunja)
- Credentials: unknown
- Volumes: `vikunja_data->/app/vikunja/files`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Memos

Fast self-hosted note-taking and knowledge capture

- Image: `ghcr.io/usememos/memos:stable`
- Container name: `memos`
- Documentation: https://www.usememos.com
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 5230->5230/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `memos_data->/var/opt/memos`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### SearXNG

Privacy-respecting metasearch engine

- Image: `searxng/searxng:latest`
- Container name: `searxng`
- Documentation: https://searxng.org
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8080->8080/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `searxng_config->/etc/searxng`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### ntfy

Simple self-hosted push notification service

- Image: `binwiederhier/ntfy:latest`
- Container name: `ntfy`
- Documentation: https://ntfy.sh
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8080->80/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `ntfy_cache->/var/cache/ntfy`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Gotify

Self-hosted real-time push notification server

- Image: `gotify/server:latest`
- Container name: `gotify`
- Documentation: https://gotify.net
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8080->80/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `gotify_data->/app/data`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Audiobookshelf

Self-hosted audiobook and podcast server

- Image: `ghcr.io/advplyr/audiobookshelf:latest`
- Container name: `audiobookshelf`
- Documentation: https://www.audiobookshelf.org
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8080->80/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `audiobookshelf_config->/config`, `audiobookshelf_metadata->/metadata`, `/path/to/audiobooks->/audiobooks`, `/path/to/podcasts->/podcasts`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - audiobookshelf mounts a host path (/path/to/audiobooks); review host-data and privilege exposure before use.
  - audiobookshelf mounts a host path (/path/to/podcasts); review host-data and privilege exposure before use.

### Calibre-Web

Web-based e-book library manager and reader

- Image: `lscr.io/linuxserver/calibre-web:latest`
- Container name: `calibre-web`
- Documentation: https://github.com/janeczsupreme/calibre-web
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8083->8083/tcp
- Environment: `PUID=1000` (calibre-web), `PGID=1000` (calibre-web), `TZ=UTC` (calibre-web)
- Credentials: unknown
- Volumes: `calibre_config->/config`, `/path/to/books->/books`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - calibre-web mounts a host path (/path/to/books); review host-data and privilege exposure before use.

### Jellyseerr

Media request and discovery tool for Jellyfin and Plex

- Image: `fallenbagel/jellyseerr:latest`
- Container name: `jellyseerr`
- Documentation: https://github.com/Fallenbagel/jellyseerr
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 5055->5055/tcp
- Environment: `LOG_LEVEL=info` (jellyseerr), `TZ=UTC` (jellyseerr)
- Credentials: unknown
- Volumes: `jellyseerr_config->/app/config`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### qBittorrent

Open-source BitTorrent client with web interface

- Image: `lscr.io/linuxserver/qbittorrent:latest`
- Container name: `qbittorrent`
- Documentation: https://www.qbittorrent.org
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8080->8080/tcp, 6881->6881/tcp
- Environment: `PUID=1000` (qbittorrent), `PGID=1000` (qbittorrent), `TZ=UTC` (qbittorrent), `WEBUI_PORT=8080` (qbittorrent)
- Credentials: unknown
- Volumes: `qbittorrent_config->/config`, `/path/to/data->/data`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - qbittorrent mounts a host path (/path/to/data); review host-data and privilege exposure before use.

### SABnzbd

Usenet download client with web interface

- Image: `lscr.io/linuxserver/sabnzbd:latest`
- Container name: `sabnzbd`
- Documentation: https://sabnzbd.org
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8080->8080/tcp
- Environment: `PUID=1000` (sabnzbd), `PGID=1000` (sabnzbd), `TZ=UTC` (sabnzbd)
- Credentials: unknown
- Volumes: `sabnzbd_config->/config`, `/path/to/data->/data`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - sabnzbd mounts a host path (/path/to/data); review host-data and privilege exposure before use.

### Homebridge

HomeKit bridge for smart home devices

- Image: `homebridge/homebridge:latest`
- Container name: `homebridge`
- Documentation: https://homebridge.io
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8581->8581/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `homebridge_data->/homebridge`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Eclipse Mosquitto

Lightweight MQTT message broker

- Image: `eclipse-mosquitto:2`
- Container name: `mosquitto`
- Documentation: https://mosquitto.org
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 1883->1883/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `mosquitto_data->/mosquitto/data`, `mosquitto_config->/mosquitto/config`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Zigbee2MQTT

Zigbee to MQTT bridge for smart home devices

- Image: `koenkk/zigbee2mqtt:latest`
- Container name: `zigbee2mqtt`
- Documentation: https://www.zigbee2mqtt.io
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8080->8080/tcp
- Environment: `TZ=UTC` (zigbee2mqtt)
- Credentials: unknown
- Volumes: `zigbee2mqtt_data->/app/data`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### MinIO

S3-compatible object storage server

- Image: `quay.io/minio/minio:latest`
- Container name: `minio`
- Documentation: https://min.io
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 9000->9000/tcp, 9001->9001/tcp
- Environment: `MINIO_ROOT_USER=minioadmin` (minio), `MINIO_ROOT_PASSWORD=minioadmin` (minio)
- Credentials: `MINIO_ROOT_USER=minioadmin` (configured; insecure demo default), `MINIO_ROOT_PASSWORD=minioadmin` (configured; insecure demo default)
- Volumes: `minio_data->/data`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - minio.MINIO_ROOT_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - minio.MINIO_ROOT_PASSWORD is a literal demo credential from templates.yaml; replace it before non-demo use.

### RabbitMQ

Reliable open-source message broker with management UI

- Image: `rabbitmq:4-management`
- Container name: `rabbitmq`
- Documentation: https://www.rabbitmq.com
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 5672->5672/tcp, 15672->15672/tcp
- Environment: `RABBITMQ_DEFAULT_USER=rabbitmq` (rabbitmq), `RABBITMQ_DEFAULT_PASS=rabbitmq` (rabbitmq)
- Credentials: `RABBITMQ_DEFAULT_USER=rabbitmq` (configured; insecure demo default), `RABBITMQ_DEFAULT_PASS=rabbitmq` (configured; insecure demo default)
- Volumes: `rabbitmq_data->/var/lib/rabbitmq`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - rabbitmq.RABBITMQ_DEFAULT_USER is a literal demo credential from templates.yaml; replace it before non-demo use.
  - rabbitmq.RABBITMQ_DEFAULT_PASS is a literal demo credential from templates.yaml; replace it before non-demo use.

### Open WebUI

Self-hosted web interface for local and remote AI models

- Image: `ghcr.io/open-webui/open-webui:main`
- Container name: `open-webui`
- Documentation: https://openwebui.com
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 3000->8080/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `open_webui_data->/app/backend/data`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Ollama

Local large language model runtime

- Image: `ollama/ollama:latest`
- Container name: `ollama`
- Documentation: https://ollama.com
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 11434->11434/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `ollama_data->/root/.ollama`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Headscale

Open-source self-hosted control server for Tailscale clients

- Image: `headscale/headscale:latest`
- Container name: `headscale`
- Documentation: https://headscale.net
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8080->8080/tcp
- Environment: unknown
- Credentials: unknown
- Volumes: `headscale_config->/etc/headscale`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified.

### Duplicati

Encrypted, incremental backup client with web interface

- Image: `lscr.io/linuxserver/duplicati:latest`
- Container name: `duplicati`
- Documentation: https://www.duplicati.com
- Verification: `partially_verified`; runtime test: `unknown`
- Ports: 8200->8200/tcp
- Environment: `PUID=1000` (duplicati), `PGID=1000` (duplicati), `TZ=UTC` (duplicati)
- Credentials: unknown
- Volumes: `duplicati_config->/config`, `/path/to/backups->/backups`, `/path/to/source->/source`
- Setup notes:
  - Use in a disposable test environment; version1.md describes these tools as testing/development software.
  - Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.
  - duplicati mounts a host path (/path/to/backups); review host-data and privilege exposure before use.
  - duplicati mounts a host path (/path/to/source); review host-data and privilege exposure before use.
