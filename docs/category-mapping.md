# Category consolidation

Issue #10 consolidates the catalog from **48 categories to 16**. Only the
`category` field in `templates.yaml` changed; template names, images, and
Compose definitions are unchanged. `Games` remains a first-class category.

## Target categories

| Category | Templates |
| --- | ---: |
| AI & Automation | 8 |
| Media & Photos | 8 |
| Media Automation | 4 |
| Productivity & Documents | 9 |
| Notes & Knowledge | 6 |
| Developer Tools | 9 |
| Databases & Messaging | 11 |
| Networking & Security | 5 |
| Remote Access | 2 |
| Monitoring & Management | 10 |
| Home & IoT | 5 |
| Communication & Notifications | 3 |
| Web & CMS | 7 |
| Games | 1 |
| Files & Backup | 4 |
| Analytics & Downloads | 6 |

## Old-to-new mapping

| Old category | Templates | New category |
| --- | ---: | --- |
| AI Interface | 1 | AI & Automation |
| Analytics | 3 | Analytics & Downloads |
| Audio Media | 1 | Media & Photos |
| Automation | 3 | AI & Automation |
| Backup | 1 | Files & Backup |
| CI/CD | 2 | Developer Tools |
| CMS | 3 | Web & CMS |
| Communication | 1 | Communication & Notifications |
| Dashboard | 2 | Monitoring & Management |
| Databases | 7 | Databases & Messaging |
| Development | 5 | Developer Tools |
| Documents | 3 | Productivity & Documents |
| Downloads | 3 | Analytics & Downloads |
| E-books | 1 | Notes & Knowledge |
| Feed Reader | 1 | Notes & Knowledge |
| File Management | 1 | Files & Backup |
| File Sync | 1 | Files & Backup |
| Finance | 1 | Productivity & Documents |
| Games | 1 | Games |
| Git | 2 | Developer Tools |
| Home | 2 | Home & IoT |
| Home Automation | 1 | Home & IoT |
| IoT | 1 | Home & IoT |
| IoT Messaging | 1 | Databases & Messaging |
| Local AI | 4 | AI & Automation |
| Management | 3 | Monitoring & Management |
| Media | 3 | Media & Photos |
| Media Automation | 3 | Media Automation |
| Media Discovery | 1 | Media Automation |
| Message Broker | 3 | Databases & Messaging |
| Monitoring | 5 | Monitoring & Management |
| Music | 2 | Media & Photos |
| Networking | 3 | Networking & Security |
| Notes | 2 | Notes & Knowledge |
| Notifications | 2 | Communication & Notifications |
| Object Storage | 1 | Files & Backup |
| Photo Management | 2 | Media & Photos |
| Productivity | 2 | Productivity & Documents |
| Recipes | 1 | Productivity & Documents |
| Remote Access | 1 | Remote Access |
| Search | 1 | Productivity & Documents |
| Security | 2 | Networking & Security |
| Tasks | 1 | Productivity & Documents |
| URL Shorteners | 1 | Web & CMS |
| VPN Control Plane | 1 | Remote Access |
| Video Surveillance | 1 | Home & IoT |
| Web | 3 | Web & CMS |
| Wiki | 2 | Notes & Knowledge |

## Per-template mapping

| Template | Old category | New category |
| --- | --- | --- |
| Nginx | Web | Web & CMS |
| Apache HTTP Server | Web | Web & CMS |
| Caddy | Web | Web & CMS |
| PostgreSQL | Databases | Databases & Messaging |
| MySQL | Databases | Databases & Messaging |
| MariaDB | Databases | Databases & Messaging |
| Redis | Databases | Databases & Messaging |
| MongoDB | Databases | Databases & Messaging |
| Portainer | Management | Monitoring & Management |
| Watchtower | Management | Monitoring & Management |
| Dozzle | Management | Monitoring & Management |
| Home Assistant | Home | Home & IoT |
| n8n | Automation | AI & Automation |
| Node-RED | Automation | AI & Automation |
| Homer | Dashboard | Monitoring & Management |
| Heimdall | Dashboard | Monitoring & Management |
| Jellyfin | Media | Media & Photos |
| Plex | Media | Media & Photos |
| Grafana | Monitoring | Monitoring & Management |
| Prometheus | Monitoring | Monitoring & Management |
| Uptime Kuma | Monitoring | Monitoring & Management |
| Nextcloud | Productivity | Productivity & Documents |
| Vaultwarden | Productivity | Productivity & Documents |
| Pi-hole | Networking | Networking & Security |
| AdGuard Home | Networking | Networking & Security |
| Gitea | Git | Developer Tools |
| WordPress | CMS | Web & CMS |
| Ghost | CMS | Web & CMS |
| Matomo | Analytics | Analytics & Downloads |
| Firefly III | Finance | Productivity & Documents |
| Code-Server | Development | Developer Tools |
| Sonarr | Media Automation | Media Automation |
| Radarr | Media Automation | Media Automation |
| Prowlarr | Media Automation | Media Automation |
| Navidrome | Music | Media & Photos |
| PhotoPrism | Photo Management | Media & Photos |
| BookStack | Wiki | Notes & Knowledge |
| Minecraft Server | Games | Games |
| Traefik | Networking | Networking & Security |
| Netdata | Monitoring | Monitoring & Management |
| Forgejo | Git | Developer Tools |
| Syncthing | File Sync | Files & Backup |
| File Browser | File Management | Files & Backup |
| Paperless-ngx | Documents | Productivity & Documents |
| Stirling-PDF | Documents | Productivity & Documents |
| Mealie | Recipes | Productivity & Documents |
| Vikunja | Tasks | Productivity & Documents |
| Memos | Notes | Notes & Knowledge |
| SearXNG | Search | Productivity & Documents |
| ntfy | Notifications | Communication & Notifications |
| Gotify | Notifications | Communication & Notifications |
| Audiobookshelf | Audio Media | Media & Photos |
| Calibre-Web | E-books | Notes & Knowledge |
| Jellyseerr | Media Discovery | Media Automation |
| qBittorrent | Downloads | Analytics & Downloads |
| SABnzbd | Downloads | Analytics & Downloads |
| Homebridge | Home Automation | Home & IoT |
| Eclipse Mosquitto | IoT Messaging | Databases & Messaging |
| Zigbee2MQTT | IoT | Home & IoT |
| MinIO | Object Storage | Files & Backup |
| RabbitMQ | Message Broker | Databases & Messaging |
| Open WebUI | AI Interface | AI & Automation |
| Ollama | Local AI | AI & Automation |
| Headscale | VPN Control Plane | Remote Access |
| Duplicati | Backup | Files & Backup |
| Immich | Photo Management | Media & Photos |
| FreshRSS | Feed Reader | Notes & Knowledge |
| GitLab CE | Development | Developer Tools |
| RustDesk Server | Remote Access | Remote Access |
| Shlink | URL Shorteners | Web & CMS |
| Grocy | Home | Home & IoT |
| Umami | Analytics | Analytics & Downloads |
| Joplin Server | Notes | Notes & Knowledge |
| Outline | Wiki | Notes & Knowledge |
| Lidarr | Music | Media & Photos |
| Bazarr | Media | Media & Photos |
| Jackett | Downloads | Analytics & Downloads |
| NocoDB | Databases | Databases & Messaging |
| InfluxDB | Databases | Databases & Messaging |
| Frigate | Video Surveillance | Home & IoT |
| Activepieces | Automation | AI & Automation |
| Changedetection.io | Monitoring | Monitoring & Management |
| PostHog | Analytics | Analytics & Downloads |
| Wallabag | Documents | Productivity & Documents |
| Mattermost | Communication | Communication & Notifications |
| NATS | Message Broker | Databases & Messaging |
| Kafka | Message Broker | Databases & Messaging |
| LM Studio | Local AI | AI & Automation |
| vLLM | Local AI | AI & Automation |
| Text Generation WebUI | Local AI | AI & Automation |
| Node.js App | Development | Developer Tools |
| FastAPI | Development | Developer Tools |
| ASP.NET | Development | Developer Tools |
| Strapi | CMS | Web & CMS |
| Jenkins | CI/CD | Developer Tools |
| Gitea Actions Runner | CI/CD | Developer Tools |
| Vault | Security | Networking & Security |
| Keycloak | Security | Networking & Security |

## Rationale

- **AI & Automation** merges model serving/chat interfaces with workflow
  automation.
- **Media & Photos** keeps streaming servers, music, audio, and photo libraries
  together; **Media Automation** holds the arr-style automation stack.
- **Productivity & Documents** includes office/document apps, finance, tasks,
  recipes, and search. **Notes & Knowledge** collects notes, wikis, e-books, and
  feed readers.
- **Developer Tools** covers source control, CI/CD, IDEs, and language runtimes.
- **Databases & Messaging** covers databases, object-relational tools, and
  message brokers (including MQTT).
- **Networking & Security** and **Remote Access** separate network
  infrastructure/security tooling from remote-desktop and VPN control planes.
- **Monitoring & Management** includes dashboards and container management.
- **Home & IoT** includes home automation and video surveillance.
- **Files & Backup** includes file sync, file management, object storage, and
  backup.
- **Analytics & Downloads** combines web analytics with download clients.
