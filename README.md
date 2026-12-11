# WinContainers Template Catalog

This repository is the public template catalog for WinContainers, a Windows app that runs Linux containers through WSLC/WSL on Windows 10 and 11.

<<<<<<< HEAD
<<<<<<< HEAD
The catalog currently contains **110 templates** across 16 categories, from simple web servers and databases to media, automation, home, and game-server stacks. Many templates expose a web UI on host port 8080, so check the documented access URL and port mappings before starting more than one at a time.
=======
The catalog currently contains **101 templates** across 16 categories, from simple web servers and databases to media, automation, home, and game-server stacks. Many templates expose a web UI on host port 8080, so check the documented access URL and port mappings before starting more than one at a time.
>>>>>>> 64b8f5f (Add Miniflux and Linkwarden templates (#24))
=======
The catalog currently contains **102 templates** across 16 categories, from simple web servers and databases to media, automation, home, and game-server stacks. Many templates expose a web UI on host port 8080, so check the documented access URL and port mappings before starting more than one at a time.
>>>>>>> 5018150 (Add access and networking templates (#21))

## How WinContainers consumes the catalog

The app downloads two files from the `main` branch of this repository:

- `templates.yaml` — the runnable Compose definitions:
  `https://raw.githubusercontent.com/japperJ/wincontainer-templates/main/templates.yaml`
- `templates.metadata.yaml` — setup enrichment (access URLs, environment, credentials, volumes, setup notes, documentation links, verification):
  `https://raw.githubusercontent.com/japperJ/wincontainer-templates/main/templates.metadata.yaml`

`templates.yaml` is the source of truth for each template's `name`, `description`, `category`, `image`, `container_name`, `website`, and `compose`. `templates.metadata.yaml` supplements it with `access`, `environment`, `credentials`, `volumes`, `setup_notes`, `documentation_urls`, and `verification`.

The app joins metadata to a template by exact `name` and then verifies `image`. Metadata is optional enrichment: if it is missing, incomplete, or fails to load, templates still list and run.

`templates.metadata.yaml` and the human-readable `docs/templates.md` are **generated** from `templates.yaml` by `tools/validate_templates_metadata.py`. Do not hand-edit them.

## Rules

These rules are mandatory for every template in this catalog:

1. **Test in WinContainers before adding.** A template must be created, started, and verified in the WinContainers app on Windows before it is merged. CI cannot replace this manual smoke test.
2. **No duplicates.** The same app under another name, the same image repository, or the same `container_name` is a duplicate. Alternative implementations of the same role (for example ErsatzTV vs Tunarr, Pterodactyl vs Pelican, or Komga vs Kavita) require a product decision and only one is added.
3. **Regenerate metadata and docs in the same PR.** Run `python tools/validate_templates_metadata.py --generate` and commit both generated files with the template change.
4. **Document port mappings and avoid new collisions.** Every host-to-container mapping must be documented, and new templates should not reuse an already-common host port without a reason.

## Proposing a template

1. Open an issue using the template request form.
2. Fork the repository or create a branch.
3. Add the entry to `templates.yaml` and regenerate metadata and docs.
4. Point WinContainers at your fork or branch catalog and complete the smoke test.
5. Open a pull request with the test evidence.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the full rules and [docs/testing.md](docs/testing.md) for the test procedure.

## Documentation

- [CONTRIBUTING.md](CONTRIBUTING.md) — duplicate policy, acceptance gate, port policy, security and review rules.
- [docs/testing.md](docs/testing.md) — step-by-step WinContainers smoke test.
- [docs/templates.md](docs/templates.md) — generated catalog documentation.
- [docs/category-mapping.md](docs/category-mapping.md) — 48-to-16 category consolidation table.
- [Roadmap (issue #29)](https://github.com/japperJ/wincontainer-templates/issues/29)

## Security note

Credentials in templates are **insecure demo defaults** meant for local testing (for example default administrator passwords or fixed login codes). Change them before exposing any container beyond your own machine, and never commit real secrets to this repository.
