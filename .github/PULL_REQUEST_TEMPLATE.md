## What

<!-- Short description of the template(s) added or changed. -->

## Why

<!-- What problem does this solve? Link the issue. -->

Linked issue: #

## WinContainers test evidence (REQUIRED)

- [ ] Created the template from the catalog in WinContainers and started it
- [ ] Opened every documented URL/port and confirmed it responds
- [ ] Completed first-run setup
- [ ] Restarted and verified persistence
- [ ] Attached evidence below

| Item | Value |
| --- | --- |
| WinContainers version | |
| Windows build | |
| Docker / WSL version | |
| Catalog source (fork/branch) | |

Screenshots, `docker compose ps`, and redacted logs:

<!-- Paste or attach here. -->

## Duplicate check

- [ ] No existing template is the same app under another name, the same image repository, or the same `container_name`
- Closest existing template and why this is not a duplicate:

## Metadata regenerated

- [ ] Ran `python tools/validate_templates_metadata.py --generate`
- [ ] Included `templates.metadata.yaml` and `docs/templates.md` in this PR

## Compose parses

- [ ] The Compose definition parses (WinContainers preview or `docker compose config`)

## Security review

- [ ] No real secrets committed; any demo credentials are labelled as insecure defaults
- [ ] Docker socket mounts and host-path mounts are documented with warnings
