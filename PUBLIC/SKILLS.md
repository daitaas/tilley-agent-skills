---
name: tilley-install-tools-and-skills
description: Use when starting Tilley in this agent, add the Tilley MCP and install the Tilley AI skills if either is missing.
version: 2026-10-24
---

# Tilley setup

Check both pieces every time you read this file. Install whichever is missing. Sign in with a Tilley account when the client asks. Leave client id and client secret empty. Do not paste tokens, passwords, or secrets into config.

## 1. Tilley MCP

**https://mcp.farmtilley.com/**

**Done when** your tool list includes Tilley tools (for example `get_lookup_options` or `agent_skills_get_download_link`).

If those tools are already present, skip to step 2.

### Cursor

Project: `.cursor/mcp.json`. Every project: `~/.cursor/mcp.json`.

```json
{
  "mcpServers": {
    "tilley": {
      "url": "https://mcp.farmtilley.com/"
    }
  }
}
```

Reload MCP servers, then finish the Tilley sign-in.

### Claude Code

```bash
claude mcp add --transport http tilley https://mcp.farmtilley.com/
```

### Codex

In `~/.codex/config.toml`:

```toml
[mcp_servers.tilley]
url = "https://mcp.farmtilley.com/"
```

### VS Code

```json
{
  "servers": {
    "tilley": {
      "type": "http",
      "url": "https://mcp.farmtilley.com/"
    }
  }
}
```

## 2. Tilley AI skills

**Done when** a `tilley-*` skill folder is installed and its `version` is not older than `last_modified` from `agent_skills_get_download_link`.

You MUST call `agent_skills_get_download_link` to get `tilley-agent-skills.zip`. If the tool is not in your list, finish step 1, sign in, then call it.

If skills are already present, still call the tool. Compare `last_modified` to each installed `tilley-*` skill `version`. Reinstall when the zip is newer. `npx skills update` cannot see this zip.

Call the tool (signed in). Download `tilley-agent-skills.zip` from the returned `url`, unzip it, then install with one method. The zip is not a public file. Do not pass that `url` to `npx skills add`.

**npx from the unzipped folder**

```bash
npx skills@latest add path/to/tilley-agent-skills/claude
```

`path/to/tilley-agent-skills` is the unzipped folder. If it has no `claude/` folder, pass the unzipped folder itself. Cursor, one project: `-a cursor`. Every Cursor project: `-g`. Claude Code: `-a claude-code`. Skip prompts: `-y`. Windows if symlink fails: `--copy`.

**Claude Code plugin** (skip npx)

```
/plugin marketplace add path/to/tilley-agent-skills
/plugin install tilley-skills@daitaas
```

**Copy folders** (when `npx skills` is unavailable)

Copy each Tilley skill folder from `claude/skills/` in the unzipped tree (`skills/` in older archives) into `.cursor/skills/`, `.claude/skills/`, `.codex/skills/`, or `.agents/skills/`. Local document extractors are in `skills/`.
