# WinContainers runtime test: Red-DiscordBot

- Template: `Red-DiscordBot` (`phasecorex/red-discordbot:latest`, digest
  `sha256:25021cc0405d8a44c490086907cda3817941392ca77fa0f4a70232c576015dc5`)
- Tested: 2026-12-11
- WinContainers: in-app session via the Wincontainer MCP server
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2, build 10.0.26340
- Compose under test: the catalog entry with service `redbot`,
  `redbot_data:/data`, and the placeholder environment
  (`TOKEN=replace-with-your-bot-token`, `PREFIX=!`, `OWNER_ID=0`, `OWNER=0`)
- Test name: container `redbot-test`, volume `redbot_test_data`

## Procedure

1. Pulled `phasecorex/red-discordbot:latest` (image build
   `PCX_DISCORDBOT_COMMIT=79e918d9c2cd87e249a1ed1a708a8b5f54f1d070`,
   `PCX_DISCORDBOT_TAG=core-audio`, created 2026-11-24).
2. Created volume `redbot_test_data` and started `redbot-test` with the
   template environment and the volume mounted at `/data`. No host ports are
   published because the bot connects outbound to Discord.
3. The first start created `/data/venv` and installed Red-DiscordBot 3.5.25
   from PyPI. The install completed successfully.
4. The entrypoint then ran the one-time configuration:

   ```text
   Setting bot owner...
   Setting bot token...
   The provided token doesn't look a valid Discord bot token. Instance's token will remain unchanged.

   Setting bot prefix(es)...

   ERROR
   The configuration file is missing the bot token and/or prefix.
   If this is the first time you are running the bot, make sure
   you specify the "TOKEN" and "PREFIX" environment variables
   (you can remove them after successfully running the bot once)
   ```

5. The container exited with code 1 (`Exited (1)`). It did not reach a Discord
   login, did not print an invite URL, and did not load any cogs.

## Result

FAILED - the container starts, installs Red-DiscordBot, and rejects the
placeholder token with a clear message, then exits 1. It requires a real
Discord bot token.

This record does not claim a Discord connection. No bot token was available in
this environment, and the template's `replace-with-your-bot-token` placeholder
is intentionally invalid.

Limitations, stated explicitly:

- A real token from the Discord Developer Portal is required to verify login,
  the invite URL, prefix commands, and cog loading. Those were not tested.
- The PhasecoreX image reads `OWNER` for owner access; `OWNER_ID` is retained in
  the template because the issue requested it, but the image ignores it. Set
  `OWNER` to a numeric Discord user ID before relying on owner-only commands.
- `restart: unless-stopped` will retry a container that exits on an invalid
  token. Set the token before first start, or the container will keep
  restarting with the same error.

## Cleanup

Removed container `redbot-test` and volume `redbot_test_data` through the
Wincontainer MCP. The pulled image was retained for reuse. Existing runtime
containers, networks, and volumes were left untouched.
