# AI Coder Prompt: Add Template Metadata To WinContainers

## Context

The WinContainers app currently reads the public catalog from:

```text
https://raw.githubusercontent.com/japperJ/wincontainer-templates/main/templates.yaml
```

Do not change that existing catalog and do not require any changes to the
`templates.yaml` file. The repository now contains a separate metadata catalog
for setup information:

```text
https://raw.githubusercontent.com/japperJ/wincontainer-templates/main/templates.metadata.yaml
```

The human-readable documentation is available at:

```text
https://github.com/japperJ/wincontainer-templates/blob/main/docs/templates.md
```

The metadata schema is available at:

```text
https://raw.githubusercontent.com/japperJ/wincontainer-templates/main/templates.metadata.schema.yaml
```

## Goal

Update the WinContainers app so that it continues to use `templates.yaml` for
the runnable container template and Compose definition, while enriching each
template with setup information from `templates.metadata.yaml`.

The app must continue to work if the metadata file is unavailable, incomplete,
or temporarily fails to load.

## Files And Responsibilities

`templates.yaml` remains the source of truth for:

- `name`
- `description`
- `category`
- `image`
- `container_name`
- `website`
- `compose`

`templates.metadata.yaml` is the source of truth for additional information:

- `access.urls`
- `access.ports`
- `environment`
- `credentials`
- `volumes`
- `setup_notes`
- `documentation_urls`
- `verification`

Do not copy Compose definitions from the metadata file. The metadata file does
not replace `templates.yaml`; it supplements it.

## How To Join The Files

The metadata file is a top-level YAML array. Match records using the existing
template `name` as the primary key and verify the match with `image`.

```text
templates.yaml.name === templates.metadata.yaml.name
templates.yaml.image === templates.metadata.yaml.image
```

Recommended algorithm:

1. Load and parse `templates.yaml` using the existing app behavior.
2. Load and parse `templates.metadata.yaml` from the same repository and branch.
3. Build a metadata map keyed by exact `name`.
4. For each template, find metadata by exact name.
5. Accept the metadata only when its `image` also equals the template image.
6. If there is no match or the image differs, use the template without enriched
   metadata and log a non-fatal warning.

Do not derive a key by lowercasing, removing spaces, or guessing from the image.
The exact existing `name` is the contract.

## Suggested Type Shape

Use equivalent types in the app's existing language. Keep unknown values as
`"unknown"` instead of converting them to false facts.

```ts
type TemplateMetadata = {
  name: string;
  image: string;
  category: string;
  description: string;
  container_name: string;
  source: "templates.yaml";
  access: {
    urls: string[];
    ports: Array<{
      service: string;
      host?: number;
      container?: number;
      mapping?: string;
      protocol: string;
      url?: string;
    }>;
    connect: Array<{
      service: string;
      protocol: "tcp" | "udp";
      host_port: number;
      container_port: number;
      address_hint?: string;
    }>;
  };
  platform?: string;
  environment: Array<{
    service: string;
    name: string;
    value: string | number | boolean;
  }>;
  credentials: Array<{
    service: string;
    name: string;
    value: string | number | boolean;
    provenance: "configured" | "image_default" | "generated" | "unknown";
    insecure_demo_default: boolean;
  }>;
  volumes: Array<{
    service: string;
    source: string;
    target: string;
    read_only: boolean;
  }>;
  requirements?: {
    eula?: boolean;
    host_network?: boolean;
    gpu?: boolean;
    privileged?: boolean;
    docker_socket?: boolean;
    devices?: string[];
  };
  resources?: {
    min_ram_mb?: number;
    recommended_ram_mb?: number;
    min_cpu?: number;
    disk_gb?: number;
  };
  data_paths?: string[];
  deprecated?: boolean;
  replacement?: string;
  setup_notes: string[];
  documentation_urls: string[];
  verification: {
    status: "partially_verified" | "verified" | "unknown" | "not_applicable";
    source: string;
    runtime_test:
      | string
      | {
          status: "passed" | "failed" | "not_run";
          app_version?: string;
          windows_build?: string;
          docker_version?: string;
          tested_at?: string;
          evidence_url?: string;
        };
  };
};
```

## What To Show In The App

Add a setup/details view for each template. Preserve the existing create/run
flow and Compose preview. Add these sections when metadata exists:

### Access

- Show browser URLs as clickable links.
- Show non-HTTP ports as `host -> container/protocol`.
- Do not assume every exposed port is an HTTP website.

### Environment

- Show required/configured environment variables.
- Display values exactly as supplied by metadata.
- Make clear that these values come from the template configuration.

### Credentials

- Show configured demo usernames and passwords when present.
- Label every credential with its `provenance`.
- Show a prominent warning when `insecure_demo_default` is true:
  `Insecure demo default. Change this before exposing the container.`
- Never describe an `unknown` value as a default.
- Do not hide the warning merely because the app is running locally.

### Storage

- Show volume source and container target.
- Identify host-path mounts because they may require permissions and expose host
  data.

### Setup Notes And Documentation

- Show every `setup_notes` item in order.
- Render every `documentation_urls` item as a clickable external link.
- Add a link to the complete catalog documentation:
  `https://github.com/japperJ/wincontainer-templates/blob/main/docs/templates.md`

### Verification

- Display the verification status.
- Explain that `partially_verified` means catalog/schema consistency was checked,
  but the container was not necessarily started by the catalog project.
- Never present `runtime_test: unknown` as a successful runtime test.

## Important Error And Fallback Behavior

The metadata is optional enrichment. The app must still list and run templates
when metadata cannot be loaded.

- If metadata fetch fails, show the normal template catalog and a non-blocking
  message that setup details are unavailable.
- If metadata parsing fails, ignore the metadata response and keep the existing
  template behavior.
- If one metadata record is malformed, ignore only that record where possible.
- If a name/image mismatch is found, do not attach that metadata to the
  template.
- Do not silently replace the existing template values with metadata values.
- Avoid making the app unusable because a documentation URL is unavailable.
- Cache metadata using the app's existing catalog cache strategy if one exists.

## Security Requirements

- Treat all values in the public metadata repository as public information.
- Do not add secrets, tokens, or private credentials to the app repository.
- Treat all configured passwords as demo values unless the metadata explicitly
  says otherwise.
- Keep the insecure-default warning visible wherever credentials are shown.
- Do not automatically pass metadata credentials to unrelated containers.
- Do not change the Compose content or environment values as part of this task.

## Acceptance Criteria

- The app still loads and runs templates using the existing `templates.yaml`.
- The app fetches and parses `templates.metadata.yaml` independently.
- Metadata is joined by exact template name and checked by image.
- Setup details are shown for a matching template.
- Credentials show their configured values and security warnings.
- Ports, URLs, environment variables, volumes, setup notes, and docs links are
  visible where available.
- Missing metadata does not prevent the app from starting or running a template.
- Metadata mismatches are handled as non-fatal errors.
- No change is made to `templates.yaml`.
- No change is made to the template repository's existing Compose definitions.
- Add automated tests for successful joining, missing metadata, image mismatch,
  malformed metadata, and insecure credential display.

## Out Of Scope

- Changing `templates.yaml`.
- Changing container images or Compose definitions.
- Automatically fixing incomplete templates.
- Starting every container as part of the app integration.
- Moving metadata into the existing template records.
- Treating documentation links as a replacement for local setup details.
