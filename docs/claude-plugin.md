# Claude plugin

This repo is the plugin. Manifest: `.claude-plugin/plugin.json`. Marketplace name `daitaas`, plugin `tilley-skills`.

The skills archive and the OpenAI zip stay as they are. This zip is only the Claude plugin.

## Zip

`s3://datanac-public-files/agent-skills/claude/tilley-plugin.zip`

https://files.farmtilley.com/agent-skills/claude/tilley-plugin.zip

Same Cognito gate as the skills archive (`agent-skills/*`). Profile `zach-agent`. No public-read ACL. Overwrite this key.

Bump the patch `version` in `.claude-plugin/plugin.json` and merge it to `main` before each build, since the script archives `origin/main`.

From the repo root. The script fetches `origin/main` and archives that commit, so a dirty working tree is not what goes in the zip.

```powershell
./docs/build-claude-plugin.ps1
aws s3 cp tilley-claude-plugin.zip s3://datanac-public-files/agent-skills/claude/tilley-plugin.zip --profile zach-agent --content-type application/zip --content-disposition "attachment; filename=tilley-claude-plugin.zip"
```

Run the script without `2>&1`. It sets `$ErrorActionPreference = 'Stop'`, and `git fetch` writes progress to stderr, so a redirect turns that into a `NativeCommandError` and the zip is not built. From an agent shell use `powershell -NoProfile -ExecutionPolicy Bypass -File ./docs/build-claude-plugin.ps1`.

Zip root is `.claude-plugin/plugin.json`, `.mcp.json`, `README.md`, and `skills/`. That is the file you upload on your own Claude account to test: Customize, Plugins, Add, Upload plugin.

## What to do online

Portal: https://claude.ai/directory/manage

The directory does not take this zip. It reads GitHub, plus the MCP URL as a second listing.

1. Use a paid Claude plan, in the organization that should own the listing. On Team or Enterprise, an Owner submits. Connect GitHub on that same organization. The account needs push access to this repo.
2. Submit new, Plugin bundle. Repository `daitaas/tilley-agent-skills`. Leave plugin path empty. Validate, fix anything marked Blocking, submit for review.
3. Submit new, MCP connector. URL `https://mcp.farmtilley.com/`. Users must sign in (OAuth). The server already allows `https://claude.ai/api/mcp/auth_callback`. Put the reviewer username and password only in this form.
4. Publish the plugin after checks pass. The repo can stay private for review. It has to be public before Publish, and that makes this whole repo public. Select Check for new commits after you flip it, then Publish. A reviewer publishes the first version unless the portal says otherwise.
5. The connector is separate. After submit it is scanned and, by default, listed as a Community connector.

Before either submit, on your own account: Customize, Connectors, add `https://mcp.farmtilley.com/`, sign in, and call a tool.

Docs: https://claude.com/docs/plugins/submit and https://claude.com/docs/connectors/building/submission

`.claude-plugin/plugin.json` sets `license` to `CC-BY-4.0`. `.mcp.json` points the plugin at `https://mcp.farmtilley.com/`. Submit the connector as well, with that same URL.
