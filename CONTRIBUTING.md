# Contributing to the WinContainers Template Catalog

Thanks for helping grow the catalog. This document covers the rules a template must satisfy before it is merged. The short version: it must be useful, unique, tested in WinContainers, and documented.

## What counts as a template

A template is one deployable app or service (or one product's Compose stack) described by an entry in `templates.yaml` with all required fields:

- `name` — unique, human-readable product name.
- `description` — one short sentence.
- `category` — an existing category where possible.
- `image` — the primary image for the template.
- `container_name` — unique across the whole catalog.
- `website` — the upstream project or documentation site.
- `compose` — a working Compose definition as a YAML literal block.

A template must run in WinContainers on Windows 10/11 with Docker/WSL2, and it must be a real, maintained application or service. Multi-service stacks are allowed when they are one product (for example an app plus its database), not a bundle of unrelated tools.

## Duplicate policy

The catalog does not accept duplicates. Any of the following counts as a duplicate:

- The same app under another name (for example "Nginx" and "Nginx Web Server").
- The same image repository, even with a different tag or a different template name.
- The same `container_name`.

An explicit database-backend variant is allowed only when the upstream application supports that backend. Keep the canonical app template and set `variant_of: <canonical template name>` on each additional template. The Compose stack must configure a distinct, supported backend; arbitrary aliases or image-tag variants remain duplicates.

Alternative implementations of the same role require a product decision, and only one is added. Examples:

- ErsatzTV vs Tunarr
- Pterodactyl vs Pelican
- Komga vs Kavita

Open an issue first and explain why the existing template is insufficient.

Allowed variants are different products that cannot substitute for each other, such as **Minecraft Bedrock vs Minecraft Java** (different clients and different server software) or an app's server and a separately useful companion tool when upstream ships them as distinct products. If in doubt, ask in an issue before writing the template.

## Mandatory WinContainers acceptance gate

A template is **not** ready for review until it has been tested in WinContainers. This is mandatory; CI cannot replace it.

Required checklist:

- [ ] Created the template from the catalog in WinContainers (pointing at your fork or branch catalog).
- [ ] Started it and confirmed every service reaches running or healthy.
- [ ] Opened every documented URL/port and confirmed it responds.
- [ ] Completed first-run setup (admin account, wizard, initial configuration).
- [ ] Restarted the container(s).
- [ ] Verified persistence (settings, account, uploaded file, or world still present).
- [ ] Attached evidence:
  - WinContainers app version
  - Windows build (`winver`)
  - Docker and WSL versions (`docker version`, `wsl --version`)
  - Screenshots of the catalog entry and the running app
  - `docker compose ps` output
  - Relevant logs, redacted of secrets

See [docs/testing.md](docs/testing.md) for the full procedure. Reviewers **must request changes** when evidence is missing or does not cover the documented access.

## Host-port policy

- **Game servers keep the upstream-native default ports** (for example 25565 for Minecraft Java, 19132/udp for Bedrock) so clients can join without extra configuration.
- **New web UIs must avoid new collisions.** Assign an unused host port in the **18xxx block** (for example `18080:80`) unless upstream requires a fixed port, and explain the exception in the PR.
- **Document every mapping** (host port, container port, protocol) in the metadata `access.ports` and `access.urls` fields. If a port is not HTTP, say so.
- **Existing templates are remapped only in approved batches.** A batch updates the Compose mapping, `templates.notes.yaml`, generated metadata/docs, the port baseline, and runtime evidence together; do not change a host port ad hoc.

## Metadata and docs

After editing `templates.yaml`, run from the repository root:

```powershell
python tools/validate_templates_metadata.py --generate
```

Commit the regenerated `templates.metadata.yaml` and `docs/templates.md` in the same pull request. Never hand-edit generated files. The metadata schema is `templates.metadata.schema.yaml`; metadata records join to templates by exact `name` and are checked against `image`.
For an explicitly supported database-backend variant, set `variant_of` to the canonical template name. The validator permits a shared primary image repository only within that declared variant group.

## Security rules

- **Never commit real secrets**, tokens, private keys, or personal data. Demo credentials only.
- Demo credentials must be obvious placeholders and labelled as insecure defaults (`insecure_demo_default: true` in metadata). The app shows a warning for them.
- **Docker socket mounts** (`/var/run/docker.sock`) give the container control over the host Docker daemon. Document why the mount is needed and warn about it in `setup_notes`.
- **Host-path mounts** expose host data and may need permissions. Use Windows paths, document them, and warn about what is shared.
- Do not mount the whole host drive or add `privileged: true` unless the template genuinely requires it and the PR explains why.

## Review process

- Fill in the pull request template completely.
- Reviewers check the duplicate policy, port mappings, regenerated metadata, Compose validity, security notes, and test evidence.
- **Reviewers must request changes if WinContainers test evidence is missing** or if any documented URL/port was not verified.
- Maintainers may ask for a product decision when a template competes with an existing one.
- A PR is merged only when metadata and docs are regenerated and the acceptance gate is satisfied.

## Entry style

- Use one of the 16 catalog categories; see [docs/category-mapping.md](docs/category-mapping.md) for the consolidation rationale.
- `container_name` must be unique, lowercase, and descriptive.
- Use **named volumes** for persistent data.
- WinContainers Compatibility Review supports only `restart: no` and `restart: always`; use `always` only when automatic restart is intended. Do not use Compose `unless-stopped` in catalog templates.
- Keep the Compose definition minimal and readable; use a `compose: |` literal block.
- Pin a major version tag when upstream provides one; `latest` is acceptable when it is the project's normal distribution.
