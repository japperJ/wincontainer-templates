#!/usr/bin/env python3
"""Generate and validate template metadata and its catalog documentation.

This intentionally uses only the Python standard library. The source catalog is
simple YAML, so the small parser below reads only the fields needed from its
embedded Compose documents and avoids introducing a runtime dependency.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "templates.yaml"
METADATA = ROOT / "templates.metadata.yaml"
DOCS = ROOT / "docs" / "templates.md"
SCHEMA = ROOT / "templates.metadata.schema.yaml"

UNKNOWN = "unknown"
COMMON_WEB_PORTS = {80, 443, 8080, 8081, 8082, 8083, 8084, 8085, 8086, 8123, 1880, 3000, 3001, 3456, 4533, 5055, 5230, 5678, 6875, 8000, 8088, 8096, 8200, 8443, 8581, 8989, 9000, 9090, 9696, 19999, 2342, 2368, 32400}


# Curated from the Compose records in templates.yaml and the repository research
# table. Keep claims local to this catalog; upstream behavior is unknown unless
# the Compose record makes it explicit.
CURATED_SETUP = {
    "Nginx": ["First run serves the image default site at http://localhost:8080; no host content is mounted.", "No login or credential is configured; application-specific access control is unknown."],
    "Apache HTTP Server": ["First run serves the image default site at http://localhost:8080; no host content is mounted.", "No login or credential is configured; application-specific access control is unknown."],
    "Caddy": ["Create ./Caddyfile before starting; the host file is mounted at /etc/caddy/Caddyfile.", "Host port 8080 is shared by several templates; change the mapping if it is occupied. HTTPS and certificates are unknown until the Caddyfile is supplied."],
    "PostgreSQL": ["The container initializes a PostgreSQL cluster in the pg_data volume on first run.", "Connect on host port 5432; the configured password is postgres and is a demo value. Database name and user are not configured here, so their defaults are unknown."],
    "MySQL": ["The container initializes database app in the mysql_data volume on first run.", "Root password is root and is a demo value; host port 3306 is exposed. No application user is configured."],
    "MariaDB": ["The container initializes database app in the mariadb_data volume on first run.", "Root password is root and is a demo value; host port 3307 maps to container port 3306. No application user is configured."],
    "Redis": ["Redis starts without a configured password or persistent volume; data is not declared durable by this Compose record.", "Connect on host port 6379. Authentication and a production persistence policy are unknown."],
    "MongoDB": ["The container initializes the admin user in the mongo_data volume on first run.", "Use admin/password from the Compose record on host port 27017; both are demo credentials."],
    "Portainer": ["First run opens the Portainer UI on http://localhost:9000 and requires creating the initial administrator account; credentials are not preconfigured.", "The Docker socket is mounted read/write, granting control over the host Docker engine; review this before use."],
    "Watchtower": ["This template has no published UI or port and watches the Docker engine through the mounted socket.", "The Docker socket is mounted read/write; update scope, schedules, and registry credentials are not configured and are unknown."],
    "Dozzle": ["Open the log viewer at http://localhost:8081; no application login is configured in Compose.", "The Docker socket is mounted read/write so container logs are exposed; review host access before use."],
    "Home Assistant": ["Create or allow ./config to be used as /config; first run creates the Home Assistant onboarding state there.", "Complete onboarding in the UI at http://localhost:8123. No credentials are preconfigured; the host network/discovery requirements are unknown."],
    "n8n": ["Open http://localhost:5678; workflow data is stored in the n8n_data volume.", "N8N_HOST and N8N_PORT are set for localhost:5678, but no authentication or encryption key is configured; login behavior is unknown."],
    "Node-RED": ["Open http://localhost:1880; flows and settings persist in the nodered_data volume.", "No admin authentication is configured in Compose; secure the editor before exposing it."],
    "Homer": ["Provide the Homer configuration under ./config, mounted as /www/assets; the directory must contain the expected site assets for a useful first run.", "Open http://localhost:8082. No login is configured; host port 8082 may be occupied by another template."],
    "Heimdall": ["Open http://localhost:8083 and complete the application setup in the persistent heimdall_config volume.", "No credentials are configured in Compose; first-run login behavior is image-dependent and unknown."],
    "Jellyfin": ["Replace /path/to/media with the host media directory before starting; it is mounted at /media.", "Open http://localhost:8096 and complete the first-run server wizard. No credentials are preconfigured; media permissions are host-dependent."],
    "Plex": ["Replace /path/to/media with the host media directory before starting; it is mounted at /data.", "Open http://localhost:32400. The Compose record sets TZ=UTC but provides no claim token or login; Plex account/setup requirements are unknown here."],
    "Grafana": ["Open http://localhost:3000 and complete or confirm the first-run administrator setup; Grafana data persists in grafana_data.", "No credentials are configured in Compose, so the initial login is image-default/unknown rather than a catalog-provided value."],
    "Prometheus": ["Create ./prometheus.yml before starting; it is mounted as /etc/prometheus/prometheus.yml and is required for the intended scrape configuration.", "Open http://localhost:9090. No authentication is configured; host port 9090 is a direct monitoring endpoint."],
    "Uptime Kuma": ["Open http://localhost:3001 and create the first administrator account; data persists in uptime_kuma_data.", "No credentials are preconfigured. Host port 3001 may conflict with another local service."],
    "Nextcloud": ["Known blocker: the Compose record references database host db but does not define a db service, so first-run installation cannot complete as written.", "The configured nextcloud/nextcloud database credentials are demo values. Add and configure a compatible database service before use; exact database setup is otherwise unknown."],
    "Vaultwarden": ["Open http://localhost:8084; data persists in vaultwarden_data.", "SIGNUPS_ALLOWED=true enables open account registration in this template. No admin token or initial login is configured; change this before exposing the service."],
    "Pi-hole": ["First run exposes the web UI at http://localhost:8085 and stores configuration in pihole_config.", "WEBPASSWORD=admin is a demo credential. Host ports 53/tcp and 53/udp must be free and can conflict with the host DNS service or AdGuard Home."],
    "AdGuard Home": ["Known first-run step: open http://localhost:8086 and complete the setup wizard; no configuration file or credentials are supplied.", "Host ports 53/tcp and 53/udp must be free. The initial wizard may change the UI/DNS bindings; exact post-setup ports and login are unknown."],
    "Gitea": ["Open http://localhost:3000 and complete the initial setup; repository data persists in gitea_data.", "SSH is exposed on host port 2222 to container port 22. Host timezone files are required on Unix-like hosts; login/database settings are not configured."],
    "WordPress": ["The bundled MySQL service initializes alongside WordPress; allow database startup before completing the installer at http://localhost:8080.", "wordpress/wordpress database credentials are demo values. Host port 8080 is shared by multiple templates; change it if occupied."],
    "Ghost": ["The bundled MySQL service is configured with database ghost and root password example; allow it to initialize before opening http://localhost:2368.", "The Ghost database credentials and URL are demo/local values. Production mail, HTTPS, and admin setup are not configured."],
    "Matomo": ["The bundled MySQL service initializes database matomo; complete the Matomo installer at http://localhost:8080 after the database is ready.", "Matomo database credentials are demo values. Host port 8080 is shared by multiple templates and may need remapping."],
    "Firefly III": ["The bundled PostgreSQL service initializes database firefly; the application may need the database to be ready before first access at http://localhost:8080.", "APP_KEY and database credentials are literal demo values. Replace them before use; host port 8080 is commonly occupied."],
    "Code-Server": ["Open http://localhost:8443; the workspace persists under code_server_config/config/workspace.", "PASSWORD and SUDO_PASSWORD are both password and are demo credentials. PUID/PGID are set to 1000; adjust for host filesystem ownership if needed."],
    "Sonarr": ["Replace /path/to/data with the host media/download tree before starting; it is mounted at /data.", "Open http://localhost:8989 and complete application setup. No login is configured in Compose; PUID/PGID are 1000."],
    "Radarr": ["Replace /path/to/data with the host media/download tree before starting; it is mounted at /data.", "Open http://localhost:7878 and complete application setup. No login is configured in Compose; PUID/PGID are 1000."],
    "Prowlarr": ["Open http://localhost:9696 and add indexers and application connections during first-run setup.", "No credentials or external download services are configured; PUID/PGID are 1000 and the required downstream services are unknown."],
    "Navidrome": ["Replace /path/to/music with the host music directory before starting; it is mounted read/write at /music.", "Open http://localhost:4533 and create the first account. ND_SCANSCHEDULE is 1h; host file permissions may require matching UID/GID configuration."],
    "PhotoPrism": ["Known blocker: PHOTOPRISM_DATABASE_SERVER is set to db:4001, while the bundled MariaDB service exposes its normal container port; database connectivity is therefore expected to fail as written.", "Admin password and database credentials are demo values. Replace /path/to/photos with the host originals directory before use."],
    "BookStack": ["The bundled MariaDB service initializes database bookstack; wait for it before opening http://localhost:6875.", "BookStack and database credentials are demo values. APP_URL is fixed to localhost:6875; host port 6875 must be reachable from clients."],
    "Minecraft Server": ["EULA=TRUE accepts the Minecraft EULA and the server initializes its world in minecraft_data on first run.", "Open the game port at host 25565. TYPE=VANILLA, VERSION=LATEST, and MEMORY=2G are configured; player access/OP credentials are not configured."],
    "Traefik": ["The Docker socket is mounted read/write and no dynamic routes or provider labels are defined in this Compose record; useful routing configuration is missing.", "Ports 80, 443, and the dashboard port 8080 are exposed. TLS certificates, dashboard authentication, and routing rules are unknown."],
    "Netdata": ["Open http://localhost:19999. Host proc/sys, passwd, and group trees are mounted read-only for host monitoring.", "SYS_PTRACE and apparmor:unconfined are requested. The host paths and elevated monitoring permissions require review; no login is configured."],
    "Forgejo": ["Open http://localhost:3000 and complete initial setup; repository data persists in forgejo_data.", "SSH is exposed on host port 2222. No database or credentials are configured in Compose; first-run setup is expected."],
    "Syncthing": ["Open http://localhost:8384 and configure folders/devices; synchronization data persists in syncthing_data.", "Host port 22000 is the sync endpoint. No device credentials or host data directories are configured, so peer setup is unknown."],
    "File Browser": ["The /srv content and /database state persist in named volumes; populate or replace the storage strategy before use.", "Open http://localhost:8080. No credentials are configured in Compose; the initial login is image-dependent and unknown."],
    "Paperless-ngx": ["The Compose record includes Redis broker and PostgreSQL db services; wait for both before opening http://localhost:8000.", "The database password is a demo value and no Paperless admin credentials or secret key are configured. Consume/import directories are not mounted, so document ingestion paths are unknown."],
    "Stirling-PDF": ["Open http://localhost:8080; application configuration persists in stirling_data mounted at /configs.", "No login or credentials are configured. Host port 8080 is shared by several templates and may need remapping."],
    "Mealie": ["Open http://localhost:9000 and complete first-run account setup; data persists in mealie_data.", "ALLOW_SIGNUP=false means account creation is restricted after initial setup. No initial credentials are supplied; exact bootstrap behavior is unknown."],
    "Vikunja": ["Open http://localhost:3456 and create the first account; files persist in vikunja_data.", "VIKUNJA_SERVICE_PUBLICURL is fixed to localhost:3456. No database, login, or mail settings are configured; those requirements are unknown."],
    "Memos": ["Open http://localhost:5230 and complete first-run account setup; data persists in memos_data.", "No credentials or external database are configured. Host port 5230 is the only declared access path."],
    "SearXNG": ["The service mounts the named searxng_config volume at /etc/searxng; usable settings and secret key are not supplied by this record.", "Open http://localhost:8080. Host port 8080 is shared by many templates; authentication and production-safe settings are unknown."],
    "ntfy": ["The command is serve and the cache persists in ntfy_cache; open http://localhost:8080 to inspect the service.", "No auth configuration, topic policy, or persistent message database is supplied. Host port 8080 may be occupied."],
    "Gotify": ["Open http://localhost:8080; application state persists in gotify_data.", "No users, tokens, or authentication settings are configured in Compose. Host port 8080 may be occupied; initial login behavior is unknown."],
    "Audiobookshelf": ["Replace /path/to/audiobooks and /path/to/podcasts with host directories before starting; both are mounted into the container.", "Open http://localhost:8080 and complete first-run account setup. Config and metadata use named volumes; host port 8080 may conflict."],
    "Calibre-Web": ["Replace /path/to/books with the host library directory before starting; it is mounted at /books.", "Open http://localhost:8083 and point the application at the library database. No credentials are configured; PUID/PGID are 1000."],
    "Jellyseerr": ["Open http://localhost:5055 and connect it to a Jellyfin or Plex server during first-run setup; neither dependency is included here.", "No login or media-server credentials are configured. The required external server URL and account are unknown."],
    "qBittorrent": ["Replace /path/to/data with the host download directory before starting; it is mounted at /data.", "Open http://localhost:8080. WEBUI_PORT=8080 and PUID/PGID=1000 are configured; initial Web UI credentials are not supplied and are image-dependent."],
    "SABnzbd": ["Replace /path/to/data with the host download directory before starting; it is mounted at /data.", "Open http://localhost:8080 and configure a Usenet server during setup. No server credentials are present; host port 8080 may conflict."],
    "Homebridge": ["Open http://localhost:8581 and complete the first-run Homebridge setup; state persists in homebridge_data.", "No plugin, pairing, or login credentials are configured. Device discovery and host networking requirements are unknown."],
    "Eclipse Mosquitto": ["The config volume is mounted at /mosquitto/config but no mosquitto.conf is supplied; create/configure it before relying on broker behavior.", "Host port 1883 is exposed without credentials in Compose. Authentication, persistence settings, and ACLs are unknown."],
    "Zigbee2MQTT": ["Known missing dependencies: no MQTT broker service or broker configuration is included; provide a reachable broker before first run.", "Known host dependency: no Zigbee coordinator device is mapped. Configure the adapter path and /app/data settings before use; login behavior is unknown."],
    "MinIO": ["The server stores objects in minio_data and exposes the API at http://localhost:9000 plus the console at http://localhost:9001.", "MINIO_ROOT_USER and MINIO_ROOT_PASSWORD are both minioadmin demo credentials. Replace them before use; ports 9000/9001 may conflict."],
    "RabbitMQ": ["The management UI is available at http://localhost:15672 and AMQP at host port 5672; state persists in rabbitmq_data.", "rabbitmq/rabbitmq are demo credentials configured by the template. Change them before exposing the broker."],
    "Open WebUI": ["Open http://localhost:3000 and complete first-run account setup; data persists in open_webui_data.", "No model backend is connected by Compose. Ollama or another compatible endpoint must be configured separately; login credentials are not preconfigured."],
    "Ollama": ["The model store persists in ollama_data; pull a model after startup before expecting inference responses.", "The API is exposed on host port 11434 with no authentication configured. GPU/device access is not declared, so acceleration is unknown."],
    "Headscale": ["Known blocker: only an empty named /etc/headscale volume is mounted; no headscale config file is supplied, so `serve` is expected to fail or be unusable until configuration is added.", "Open host port 8080 only after a valid config is installed. Server URL, database, keys, and client login/bootstrap details are unknown."],
    "Duplicati": ["Replace /path/to/backups and /path/to/source with real host directories before creating a backup job.", "Open http://localhost:8200 and configure a destination and encryption passphrase during first run. No credentials are configured; PUID/PGID are 1000."],
    "Activepieces": ["Open http://localhost:8080 and complete the initial setup after the PostgreSQL database initializes.", "Change AP_ENCRYPTION_KEY and AP_JWT_SECRET before exposing the platform; bundled database credentials are demo values."],
    "Bazarr": ["Replace /path/to/movies and /path/to/tv with host media directories before starting; both are mounted into the container.", "Open http://localhost:6767 and configure Sonarr/Radarr connections during setup. No credentials are configured; PUID/PGID are 1000."],
    "Changedetection.io": ["Open http://localhost:5000 and create the first account; watch data persists in changedetection_data.", "No SMTP or notification providers are configured. PUID/PGID are 1000; host port 5000 must be reachable from monitoring sources."],
    "Frigate": ["Known hardware dependency: Frigate requires a GPU or AI accelerator (e.g., Google Coral) for real-time object detection.", "The config volume is mounted at /config but no frigate.yml is supplied; create one before first run with camera feeds and detection zones. HTTP and RTMP ports are exposed."],
    "FreshRSS": ["Open http://localhost:8080 and complete the FreshRSS installation wizard; feeds and settings persist in freshrss_data.", "CRON_MIN=1,31 schedules the feed refresher twice per hour. No admin credentials are preconfigured in Compose; host port 8080 is shared by many templates."],
    "GitLab CE": ["First run initializes the GitLab configuration and data directories; allow 3-5 minutes for startup before accessing http://localhost:8080.", "external_url is set to http://localhost:8080. The initial root password is generated and shown during first access; SSH is exposed on host port 2222 as an alternative."],
    "Grocy": ["Open http://localhost:9283 and register the first user; household data persists in grocy_data.", "No demo credentials are supplied. Default location and stock settings are image-dependent; plugins directory is empty by default."],
    "Immich": ["The bundled PostgreSQL and Redis services must be ready before the Immich server starts; allow a few minutes on first run.", "Open http://localhost:2283 and create the first admin account; photos persist in immich_photos. DB_USERNAME/DB_PASSWORD are demo credentials."],
    "InfluxDB": ["Open http://localhost:8086 and complete the initial onboarding; time-series data persists in influxdb_data.", "INFLUXDB_ADMIN_USER and INFLUXDB_ADMIN_PASSWORD are demo credentials. Buckets, tokens, and retention policies are not configured by Compose."],
    "Jackett": ["Replace /path/to/downloads with the host download directory before starting; it is mounted at /downloads.", "Open http://localhost:9117 and configure indexers during setup. No credentials are configured; PUID/PGID are 1000."],
    "Joplin Server": ["The bundled PostgreSQL service initializes database joplin; wait for it before accessing the API at http://localhost:22300.", "All database credentials are demo values. APP_BASE_URL is fixed to localhost:22300; mail and email sync settings are not configured."],
    "Lidarr": ["Replace /path/to/music and /path/to/downloads with host directories before starting; both are mounted into the container.", "Open http://localhost:8686 and complete application setup. No login is configured in Compose; PUID/PGID are 1000 and download client settings are unknown."],
    "Mattermost": ["The bundled PostgreSQL service initializes database mattermost; allow database initialization before accessing http://localhost:8065.", "MM_USERNAME and MM_PASSWORD are demo database credentials. No admin account, email, or team settings are configured in Compose."],
    "NocoDB": ["Open http://localhost:8080 and create the first project; data persists in nocodb_data using the built-in SQLite store.", "No external database, email, or credentials are configured. Production use should add a PostgreSQL backend; host port 8080 may conflict."],
    "Outline": ["The bundled PostgreSQL and Redis services must be ready before Outline starts; allow their initialization on first run.", "Open http://localhost:3000 after startup. SECRET_KEY and UTILS_SECRET must be changed before production use; Slack/OIDC SSO and email are not configured."],
    "PostHog": ["The bundled PostgreSQL and Redis services start alongside PostHog; allow a few minutes for database migrations before accessing http://localhost:8000.", "Database credentials are demo values. SMTP, SSO, and feature-flag configuration are not supplied; first access creates the initial organization and user."],
    "RustDesk Server": ["The hbbs (signal) and hbbr (relay) services share the rustdesk_data volume; both must be running for peer-to-peer connections.", "Ports 21115-21119 are used for remote desktop protocol. No relays, keys, or authentication are configured in Compose; replace rustdesk.example.com with the actual server address in hbbs command if needed."],
    "Shlink": ["The bundled PostgreSQL service initializes database shlink; wait for it before accessing the API at http://localhost:8080.", "DEFAULT_DOMAIN is localhost:8080 and database credentials are demo values. Short URLs created via the API will use the configured domain; the web interface is available through a separate Shlink web-client."],
    "Umami": ["The bundled PostgreSQL service initializes database umami; wait for it before opening http://localhost:3000.", "APP_SECRET must be changed before production use. Database credentials are demo values; host port 3000 may conflict with other templates."],
    "Wallabag": ["The bundled PostgreSQL service initializes database wallabag; allow database setup before completing the installer at http://localhost:8080.", "All database credentials are demo values. DOMAIN_NAME is set to http://localhost:8080 and mailer settings are left unconfigured (127.0.0.1 placeholder)."],
    "NATS": ["Open http://localhost:4222 to reach the NATS client port; no HTTP UI is exposed by this image.", "Connect clients on host port 4222. Authentication and TLS are not configured by this Compose record; secure the broker before exposing it."],
    "Kafka": ["The broker listens for client traffic on host port 9092 and uses an internal controller listener on 9093.", "ALLOW_PLAINTEXT_LISTENER=yes enables unauthenticated plaintext access; replace it with TLS/SASL before any non-local use."],
    "LM Studio": ["Open http://localhost:1234 to use the OpenAI-compatible local model server after loading a model.", "No authentication is configured in Compose; the API is exposed on host port 1234. GPU/accelerator access is not declared."],
    "vLLM": ["Open http://localhost:8000 for the OpenAI-compatible inference API after starting a served model.", "No authentication or TLS is configured; the API is exposed on host port 8000. GPU/accelerator access is not declared."],
    "Text Generation WebUI": ["Open http://localhost:7860 to use the local LLM web interface after loading a model.", "No authentication is configured in Compose; the UI is exposed on host port 7860. Model storage and GPU access are not declared."],
    "Node.js App": ["This starter runs the node:latest image with no application code or command; supply your own CMD/entrypoint to serve traffic.", "Host port 8080 is shared by many templates and may need remapping. No login or credentials are configured."],
    "FastAPI": ["Open http://localhost:8000 to reach the uvicorn/gunicorn FastAPI server; supply your own application module to serve.", "No application code or authentication is configured in Compose; host port 8000 is shared by several templates."],
    "ASP.NET": ["Open http://localhost:5000 to reach the ASP.NET Core runtime; supply your own application DLL/entrypoint to serve.", "No application code or authentication is configured in Compose; host port 5000 may be occupied by another service."],
    "Strapi": ["Open http://localhost:1337 to access the Strapi admin after the first-run setup.", "No admin credentials or database connection are configured in this minimal Compose record; complete the setup in the UI."],
    "Jenkins": ["First run prints the initial administrator password to the container logs; use it to unlock http://localhost:8082.", "No credentials are preconfigured in Compose; the web UI on host port 8082 may conflict with other local services."],
    "Gitea + Runner": ["Open http://localhost:3002 and complete the Gitea initial setup; repository data persists in the gitea volume.", "The act_runner service has no registration token configured; register it against the Gitea instance before jobs will run. Host port 3002 may conflict with other local services."],
    "Vault": ["The Vault listener is exposed on host port 8200; initialize and unseal it before use.", "No TLS, storage backend, or root token policy is configured in this minimal Compose record; secure the server before exposing it. Host port 8200 may conflict with Duplicati."],
    "Keycloak": ["Open http://localhost:8083 to access the Keycloak admin console after first run.", "No admin credentials or database are configured in this minimal Compose record; complete realm setup in the UI. Host port 8083 may conflict with Heimdall or Calibre-Web."],
}


def scalar(value: str):
    value = value.strip()
    if not value:
        return ""
    if value.startswith("\"") and value.endswith("\""):
        return json.loads(value)
    if value.startswith("'") and value.endswith("'"):
        return value[1:-1].replace("''", "'")
    if value in {"true", "false"}:
        return value == "true"
    if re.fullmatch(r"-?\d+", value):
        return int(value)
    return value


def parse_templates(text: str) -> list[dict]:
    records = []
    for block in re.split(r"(?m)^- name: ", text)[1:]:
        lines = block.splitlines()
        name = lines[0].strip()
        record = {"name": name}
        compose_at = next(i for i, line in enumerate(lines) if line == "  compose: |")
        for line in lines[:compose_at]:
            match = re.match(r"^  ([a-z_]+): (.*)$", line)
            if match:
                record[match.group(1)] = scalar(match.group(2))
        compose = lines[compose_at + 1 :]
        record["services"] = parse_compose(compose)
        records.append(record)
    return records


def parse_compose(lines: list[str]) -> dict:
    services: dict[str, dict] = {}
    service = None
    section = None
    for line in lines:
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip())
        content = line.strip()
        if indent == 6 and content.endswith(":"):
            service = content[:-1]
            services[service] = {"ports": [], "environment": {}, "volumes": []}
            section = None
        elif service and indent == 8 and content.endswith(":"):
            section = content[:-1]
        elif service and section == "environment" and indent == 10 and ":" in content:
            key, value = content.split(":", 1)
            services[service]["environment"][key] = scalar(value)
        elif service and section in {"ports", "volumes"} and indent == 10 and content.startswith("-"):
            services[service][section].append(scalar(content[1:].strip()))
        elif service and indent == 8 and ":" in content:
            key, value = content.split(":", 1)
            services[service][key] = scalar(value)
    return services


def access_for(services: dict[str, dict]) -> dict:
    ports = []
    urls = []
    for service, config in services.items():
        for mapping in config["ports"]:
            value = str(mapping)
            protocol = "tcp"
            if "/" in value:
                value, protocol = value.rsplit("/", 1)
            pieces = value.split(":")
            if len(pieces) == 2 and pieces[0].isdigit() and pieces[1].isdigit():
                host, container = map(int, pieces)
                item = {"service": service, "host": host, "container": container, "protocol": protocol}
                if container in COMMON_WEB_PORTS:
                    item["url"] = f"http://localhost:{host}"
                    urls.append(item["url"])
                ports.append(item)
            else:
                ports.append({"service": service, "mapping": value, "protocol": protocol})
    return {"urls": sorted(set(urls)), "ports": ports}


def metadata_for(template: dict) -> dict:
    services = template["services"]
    credentials = []
    volumes = []
    env = []
    warnings = []
    for service, config in services.items():
        for key, value in config["environment"].items():
            env.append({"service": service, "name": key, "value": value})
            if re.search(r"(pass|secret|key|token|user(name)?)", key, re.I):
                credentials.append({"service": service, "name": key, "value": value, "provenance": "configured", "insecure_demo_default": value not in {UNKNOWN, ""}})
                if value not in {UNKNOWN, ""}:
                    warnings.append(f"{service}.{key} is a literal demo credential from templates.yaml; replace it before non-demo use.")
        for raw in config["volumes"]:
            parts = str(raw).split(":")
            if len(parts) >= 2:
                source, target = parts[0], parts[1]
                read_only = len(parts) > 2 and parts[2] == "ro"
                item = {"service": service, "source": source, "target": target, "read_only": read_only}
                volumes.append(item)
                if source.startswith("/") or source == ".":
                    warnings.append(f"{service} mounts a host path ({source}); review host-data and privilege exposure before use.")
            else:
                volumes.append({"service": service, "source": str(raw), "target": UNKNOWN, "read_only": False})
    if not credentials:
        credentials = [{"service": UNKNOWN, "name": UNKNOWN, "value": UNKNOWN, "provenance": "unknown", "insecure_demo_default": False}]
    notes = CURATED_SETUP.get(template["name"])
    if notes is None:
        raise ValueError(f"missing curated setup notes for {template['name']}")
    status = "unknown" if template["name"] in {"Nextcloud", "PhotoPrism", "Zigbee2MQTT", "Headscale"} else "partially_verified"
    return {
        "name": template["name"],
        "image": template["image"],
        "category": template["category"],
        "description": template["description"],
        "container_name": template["container_name"],
        "source": "templates.yaml",
        "access": access_for(services),
        "environment": env or [{"service": UNKNOWN, "name": UNKNOWN, "value": UNKNOWN}],
        "credentials": credentials,
        "volumes": volumes or [{"service": UNKNOWN, "source": UNKNOWN, "target": UNKNOWN, "read_only": False}],
        "setup_notes": [*notes, *warnings],
        "documentation_urls": [template["website"]],
        "verification": {"status": status, "source": "templates.yaml and repository research table", "runtime_test": UNKNOWN},
    }


def yaml_scalar(value) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    return json.dumps(str(value), ensure_ascii=True)


def dump_yaml(value, indent=0) -> list[str]:
    pad = " " * indent
    lines = []
    if isinstance(value, dict):
        for key, item in value.items():
            if isinstance(item, (dict, list)):
                lines.append(f"{pad}{key}:")
                lines.extend(dump_yaml(item, indent + 2))
            else:
                lines.append(f"{pad}{key}: {yaml_scalar(item)}")
    elif isinstance(value, list):
        for item in value:
            if isinstance(item, dict):
                first = next(iter(item))
                lines.append(f"{pad}- {first}: {yaml_scalar(item[first])}" if not isinstance(item[first], (dict, list)) else f"{pad}- {first}:")
                if isinstance(item[first], (dict, list)):
                    lines.extend(dump_yaml(item[first], indent + 4))
                for key, nested in list(item.items())[1:]:
                    if isinstance(nested, (dict, list)):
                        lines.append(f"{pad}  {key}:")
                        lines.extend(dump_yaml(nested, indent + 4))
                    else:
                        lines.append(f"{pad}  {key}: {yaml_scalar(nested)}")
            else:
                lines.append(f"{pad}- {yaml_scalar(item)}")
    return lines


def parse_generated_yaml(text: str):
    """Parse the JSON-shaped subset emitted by this script."""
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        raise SystemExit("metadata must be generated JSON-shaped YAML; run --generate")


def render_docs(metadata: list[dict]) -> str:
    lines = ["# Container Templates", "", "Generated from `templates.metadata.yaml` by `tools/validate_templates_metadata.py`.", "", f"Catalog entries: **{len(metadata)}**", "", "Unknown values are explicit. `partially_verified` means the record was derived from the catalog and checked for structural consistency, but the container was not started in a runtime.", "", "Credentials shown here are local/demo values from the template. Change them before exposing a container beyond a trusted development machine.", ""]
    categories = {}
    for item in metadata:
        categories.setdefault(item["category"], []).append(item)
    for category in sorted(categories):
        lines += [f"## {category}", "", "| Template | Image | Access | Verification |", "| --- | --- | --- | --- |"]
        for item in categories[category]:
            access = ", ".join(item["access"]["urls"]) or ", ".join(f"{p.get('host', p.get('mapping', '?'))}->{p.get('container', '?')}/{p['protocol']}" for p in item["access"]["ports"]) or "unknown"
            lines.append(f"| {item['name']} | `{item['image']}` | {access} | {item['verification']['status']} |")
        lines.append("")
    lines += ["## Per-template notes", "", "Each entry below preserves configured environment, credentials, volumes, setup notes, and documentation links from metadata.", ""]
    for item in metadata:
        credential_text = ", ".join(f"`{c['name']}={c['value']}` ({c['provenance']}; insecure demo default)" for c in item["credentials"] if c["name"] != UNKNOWN) or "unknown"
        lines += [f"### {item['name']}", "", f"{item['description']}", "", f"- Image: `{item['image']}`", f"- Container name: `{item['container_name']}`", f"- Documentation: {', '.join(item['documentation_urls'])}", f"- Verification: `{item['verification']['status']}`; runtime test: `{item['verification']['runtime_test']}`", "- Ports: " + (", ".join(f"{p.get('host', p.get('mapping', '?'))}->{p.get('container', '?')}/{p['protocol']}" for p in item["access"]["ports"]) or "unknown"), "- Environment: " + (", ".join(f"`{e['name']}={e['value']}` ({e['service']})" for e in item["environment"] if e["name"] != UNKNOWN) or "unknown"), "- Credentials: " + credential_text, "- Volumes: " + (", ".join(f"`{v['source']}->{v['target']}`" for v in item["volumes"] if v["source"] != UNKNOWN) or "unknown"), "- Setup notes:"]
        lines.extend(f"  - {note}" for note in item["setup_notes"])
        lines.append("")
    return "\n".join(lines)


def validate(metadata: list[dict], templates: list[dict], schema: dict) -> list[str]:
    errors = []
    if len(metadata) != len(templates):
        errors.append(f"entry count mismatch: templates={len(templates)} metadata={len(metadata)}")
    expected = {(t["name"], t["image"]) for t in templates}
    actual = {(m.get("name"), m.get("image")) for m in metadata}
    if expected != actual:
        errors.append("name/image join mismatch")
    required = set(schema["items"]["required"])
    allowed = set(schema["items"]["properties"])
    for item in metadata:
        missing = required - item.keys()
        if missing:
            errors.append(f"{item.get('name', UNKNOWN)} missing {sorted(missing)}")
        extra = set(item) - allowed
        if extra:
            errors.append(f"{item.get('name', UNKNOWN)} has schema-unknown fields {sorted(extra)}")
        if item.get("source") != "templates.yaml":
            errors.append(f"{item.get('name', UNKNOWN)} has an invalid source")
        if item.get("verification", {}).get("status") not in {"partially_verified", "verified", "unknown", "not_applicable"}:
            errors.append(f"{item.get('name', UNKNOWN)} has invalid verification status")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--generate", action="store_true", help="regenerate metadata and documentation")
    args = parser.parse_args()
    templates = parse_templates(TEMPLATES.read_text(encoding="utf-8"))
    generated = [metadata_for(template) for template in templates]
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    if schema.get("minItems") != 98 or schema.get("maxItems") != 98:
        print("ERROR: schema must require exactly 85 entries")
        return 1
    if args.generate:
        METADATA.write_text(json.dumps(generated, indent=2) + "\n", encoding="utf-8")
        DOCS.parent.mkdir(exist_ok=True)
        DOCS.write_text(render_docs(generated), encoding="utf-8")
        metadata = generated
    else:
        metadata = parse_generated_yaml(METADATA.read_text(encoding="utf-8"))
    errors = validate(metadata, templates, schema)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    if DOCS.read_text(encoding="utf-8") != render_docs(metadata):
        print("ERROR: generated docs are not deterministic")
        return 1
    print("OK: metadata satisfies the checked-in schema contract")
    print("OK: docs/templates.md matches deterministic metadata rendering")
    print(f"OK: {len(metadata)} metadata entries join to templates.yaml by name/image")
    print("OK: required metadata fields and verification statuses are valid")
    if args.generate:
        print("OK: docs/templates.md generated from metadata")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
