# Game panel decision: Pterodactyl / Pelican (issue #18)

- Issue: [#18 Games pack 8 (advanced): Pterodactyl or Pelican game panel](https://github.com/japperJ/wincontainer-templates/issues/18)
- Decision date: 2026-12-11
- Decision: **Not planned. Do not add a Pterodactyl or Pelican template to the catalog.**
- Test environment: WinContainers `0.2.2-local` (`0.2.2.0`), Windows 11 Pro Insider Preview build `26340`, WSLC/WSL `3.0.5.0`, kernel `6.18.58.1`
- Evidence: runtime tests below, performed through the WinContainers MCP server in the elevated WSLC session.

## Summary

A game panel is two products: the web panel (PHP + MariaDB + Redis) and
**Wings**, the node daemon that actually creates, starts, and supervises game
servers as Docker containers. The panel is not useful without a working Wings
node, so the issue explicitly forbids adding a panel-only entry.

The panel containers can run under WSLC. **Wings cannot.** Wings requires a
Docker engine and a Docker socket on its node. The WSLC runtime used by
WinContainers does not expose a Docker socket to workload containers, does not
provide a reachable Docker TCP API, and does not allow the privileges and
cgroup/namespace access needed to run a nested Docker daemon. The official
Pelican Wings image (v1.0.0) starts under WSLC and then exits with:

```text
FATAL: Unable to get Docker info: failed to connect to the docker API at
unix:///var/run/docker.sock; check if the path is correct and if the daemon is
running: dial unix /var/run/docker.sock: connect: no such file or directory
```

Because Wings is unusable, adding the panel would produce a template that
loads a web UI but cannot create, start, or manage a single game server. That
is exactly the outcome issue #18 says must not be shipped.

## What was evaluated

| Candidate | Panel | Node daemon | Notes |
| --- | --- | --- | --- |
| Pterodactyl | `ghcr.io/pterodactyl/panel` (community image) + MariaDB + Redis | Wings, a Linux binary run by systemd as root on a Docker host | Wings is installed on the node, not published as a supported container image. |
| Pelican | `ghcr.io/pelican/panel` (official image) + MariaDB + Redis | `ghcr.io/pelican/wings` (official image) or binary + systemd | Pelican is the modernized fork and the better-supported container path. |

Both panels require MariaDB and Redis. Both Wings implementations are
Docker-controlling daemons: Wings starts game servers as sibling Docker
containers, manages cgroups and port allocations, and must be able to talk to
the Docker engine that owns those containers.

Official requirements:

- Pterodactyl Wings: Linux system capable of running Docker containers, Docker
  CE installed, Wings run as root via systemd.
  <https://docs.pterodactyl.io/wings/installing>
- Pelican Wings: Linux host with Docker CE, Wings run as root via systemd.
  <https://pelican.dev/docs/wings/install/>
- Pelican panel: Docker Compose with MariaDB, Redis, and the panel image.
  <https://pelican.dev/docs/panel/install/>
- Pelican's own Wings Compose example mounts `/var/run/docker.sock`,
  `/var/lib/docker/containers`, `/etc/pelican`, `/var/lib/pelican`, and creates
  a `wings0` bridge:
  <https://github.com/pelican/wings/blob/main/docker-compose.example.yml>

The Compose example does not make Docker available. It assumes a Docker engine
already exists on the host and only arranges for Wings to reach it.

## Runtime tests

All containers were created in the elevated WinContainers session. Names were
prefixed `panel-`; the panel UI port was reserved at `18400` but was not needed
because the decision was made before adding a panel-only stack.

### 1. WSLC container capabilities

An `alpine:latest` probe was run as `panel-wings-probe`:

```text
uid=0(root) ...
CapInh: 0000000000000000
CapPrm: 00000000a80425fb
CapEff: 00000000a80425fb
CapBnd: 00000000a80425fb
Seccomp: 2
cgroup on /sys/fs/cgroup type cgroup2 (ro,nosuid,nodev,noexec,relatime)
mount: permission denied (are you root?)
unshare: unshare(0x20000): Operation not permitted
```

`0x00000000a80425fb` is the default Docker capability set. It does **not**
include `CAP_SYS_ADMIN`, `CAP_NET_ADMIN`, `CAP_SYS_MODULE`, or the other
capabilities a Docker-in-Docker daemon needs. The cgroup v2 hierarchy is
mounted read-only, and both `mount` and `unshare` are denied. A nested Docker
daemon cannot be started inside a WSLC container as configured by
WinContainers.

### 2. No Docker socket and no Docker TCP API

The probe found no Docker socket at any of the usual locations:

```text
missing: /var/run/docker.sock
missing: /run/docker.sock
missing: /run/host-services/docker.proxy.sock
missing: /var/run/docker.sock.raw
```

Binding the host path did not help. The WinContainers volume parser resolved
`/var/run/docker.sock` as a **Windows** path, `C:\var\run\docker.sock`, and
created it as an empty directory:

```text
Mounts:
  Destination: /var/run/docker.sock
  Source:      C:\var\run\docker.sock
  Type:        bind
```

A directory is not a Unix socket. Even if a file existed at that Windows path,
it would be bind-mounted as a regular file, not as a live Docker socket.

The default bridge gateway was `172.17.0.1`. Docker's common TCP API ports
were closed, and the Windows host address likewise had no Docker API:

```text
closed: 172.17.0.1:2375
closed: 172.17.0.1:2376
closed: 172.17.0.1:2377
closed: 192.168.0.1:2375
closed: 192.168.0.1:2376
closed: 192.168.0.1:2377
```

`host.docker.internal` resolves to `192.168.0.54` in this environment, but no
Docker API is listening there.

### 3. Official Pelican Wings image starts, then fails

The official image was pulled and run:

```text
ghcr.io/pelican/wings:latest
wings v1.0.0
```

`wings version` runs correctly, so the image and binary architecture are fine.
Running Wings with a valid minimal config and persistent bind mounts started
the daemon and then produced:

```text
INFO: writing log files to disk path=/var/log/pelican/wings.log
INFO: loading configuration from file config_file=/etc/pelican/config.yml
FATAL: Unable to get Docker info: failed to connect to the docker API at
unix:///var/run/docker.sock; check if the path is correct and if the daemon is
running: dial unix /var/run/docker.sock: connect: no such file or directory
```

Container exit code: `1`. The failure is at Wings' startup Docker probe, before
it can read servers from the panel or create a game container.

The same result was reproduced with the released `wings_linux_amd64` v1.0.0
binary in an Alpine container with stderr redirected to stdout, so the failure
is not specific to the distroless image's log handling.

### 4. WinContainers cannot express the required node privileges

The catalog Compose schema and the WinContainers app assembly were inspected.
The template service model carries `image`, `ports`, `volumes`, and
`environment`. The app assembly contains no `privileged`, `cap_add`,
`network_mode`, `pid`, `security_opt`, or equivalent keys for a node
container. A Compose file that added `privileged: true` would not be honored by
the current WinContainers template runner; it is not a Docker Compose engine.

Even with Docker socket access, Wings creates game-server containers inside
the Docker engine it manages. Under WSLC those containers would live inside
the outer container's runtime, and their ports would not automatically be
published to Windows. WinContainers publishes the outer container's ports; it
has no mechanism for forwarding arbitrary ports opened by nested containers.
A working panel would need both nested container support and nested port
publishing.

## Why a panel-only template is not acceptable

The issue states: "Do not add a panel entry that only starts the web UI while
Wings is unusable." A panel without a node can display an installer and an
empty admin area, but it cannot create a server, install an egg, start a
server, or stream a console. That is a broken product experience and a
misleading catalog entry, so no `templates.yaml` entry was added.

The panel UI was therefore not smoke-tested as a standalone stack. The Wings
daemon was tested directly because it is the component that determines whether
the product can work at all.

## Security note

Wings is intentionally a root-level daemon with control of the Docker engine.
Mounting `/var/run/docker.sock` gives a container the ability to start, stop,
and delete containers, mount host paths, and effectively take over the host
runtime. Running Wings with `privileged: true` would be even broader. Shipping
that as a one-click catalog template without a working, reviewed isolation
model would be a significant security regression. This is a second reason not
to add the template while the runtime cannot isolate the node.

## What would be needed for Wings to work

All of the following would be required; none is available in WinContainers
0.2.2 on WSLC 3.0.5.0:

1. **A Docker-compatible engine reachable from the Wings container.** WSLC
   would need to expose a mountable Docker API Unix socket (or an authenticated
   TCP endpoint) to workload containers. The socket must remain a socket, not
   be translated into a Windows path.
2. **Privileged/nested container support.** WSLC would need to allow
   `CAP_SYS_ADMIN`, `CAP_NET_ADMIN`, a writable cgroup namespace, `mount`, and
   `unshare` for a node container, or provide a supported Docker-in-Docker
   mode. The current seccomp profile and read-only cgroup mount block this.
3. **Nested port publishing.** Game-server ports opened by containers created
   by Wings would need to be forwarded from the inner Docker network to Windows
   host ports. Publishing only the Wings API port is not enough.
4. **Template support for the node container.** WinContainers would need to
   parse and honor `privileged`, `cap_add`, `pid`, `devices`, `security_opt`,
   and Linux host-path mounts, with clear warnings in the UI. The current
   template runner only handles image, ports, volumes, and environment.
5. **A reviewed security model.** A Docker-socket daemon is root-equivalent.
   The catalog would need an explicit warning, a documented threat model, and a
   deliberate decision that this exposure is acceptable for a local desktop
   catalog.
6. **Upstream support for a containerized node.** Pelican's Wings image is a
   useful start, but it still assumes a Docker socket and host Docker
   directories. Pterodactyl Wings is a host binary and has no supported Windows
   build. Either project would need a documented "Wings in Docker against a
   remote engine" mode, including how it discovers and publishes game ports.

An alternative architecture is possible outside the template catalog: install
Docker and Wings in a full WSL2 distribution or Linux VM, run Wings there, and
point the panel at that node. That is not a WSLC template, requires manual
installation and service management, and still needs the security review
above. It could be documented separately as an advanced self-hosting guide,
but it must not be presented as a one-click catalog template.

## Resolution

- No template added to `templates.yaml`.
- No metadata or generated docs changed.
- Issue #18 should be closed as **not planned** with a link to this document.
- Revisit only if WSLC gains a supported Docker socket/nested-container path and
  WinContainers adds the corresponding template privileges and port forwarding.

## Cleanup

Removed all test containers with the `panel-` prefix, including the Alpine
probes and both Wings runs. Removed the `C:\var\run\docker.sock` and
`C:\var\lib\docker` directories that the bind-mount test created. No named
volumes or networks were created for this evaluation. The pulled
`ghcr.io/pelican/wings:latest` image was removed after the test; the pre-existing
`alpine:latest` image was left in place.
