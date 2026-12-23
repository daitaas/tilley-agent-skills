# Tilley Agent Skills

Agent skills for [Tilley](https://www.tilleyag.com/) farms, marketing, crop insurance, RMA dates and offers, futures quotes, SCN, budgets, and ARC/PLC, plus PDF, Word, and Excel transcription.

Each skill reads the signed-in account through the Tilley MCP and reports figures from that session. Agents and brokers read their clients the same way, one client at a time or the whole book at once. If a tool returns no rows, the skill says so.

Works with **Cursor**, **Claude Code**, **Codex**, and any agent that reads `SKILL.md` files.

## Add the Tilley MCP

The producer server is remote HTTP. There is no package to install. When the client asks you to sign in, use your Tilley account. Leave client id and client secret empty: the server publishes its own OAuth metadata. Do not paste access tokens, passwords, or client secrets into a config file or into this repo.

**https://mcp.farmtilley.com/**

MCP calls are `POST /` and require that sign-in. A browser open of the same URL is a read-only tool list.

## Hey Tilley

Hey Tilley is the Tilley chat client. Use it when you do not have your own agent, such as Cursor, Copilot, Claude, or ChatGPT.

**https://chat.totilley.com/**

Sign in with your Tilley account. Hey Tilley is already connected to the Tilley MCP, so there is no server to add. The skill install steps further down are for an agent you run yourself.

## Connect your agent

### Cursor

Settings, MCP, or a config file. Project: `.cursor/mcp.json`. Every project: `~/.cursor/mcp.json`.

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

## Install the skills

Unzip the download, then replace `path/to/tilley-agent-skills` below with the path to the unzipped folder.

### Cursor

```bash
npx skills@latest add path/to/tilley-agent-skills -a cursor
```

A project install lands in `.agents/skills/`. Add `-g` to install into `~/.cursor/skills/` for every project.

### Codex and other agents

```bash
npx skills@latest add path/to/tilley-agent-skills
```

The installer asks which skills and which agents. Pass `-a codex`, `-a claude-code`, or `-a '*'` to skip the prompt.

### Claude Code

Use the installer with `-a claude-code`, or the plugin (one or the other; both installs every skill twice):

```
/plugin marketplace add path/to/tilley-agent-skills
/plugin install tilley-skills@daitaas
```

### Manual

Copy a folder from `skills/` into `.cursor/skills/`, `.claude/skills/`, `.codex/skills/`, or `.agents/skills/`. Each folder stands alone.

## Skills

All skills are **model-invoked**: the agent reaches for them when a question fits, and you can name them directly.

- **[tilley-clients](./skills/tilley-clients/SKILL.md)**: For agents and brokers. Lists clients, resolves a client by name, and answers whole-book questions: marketing position, sales, trades waiting to post, and who plants a crop where.
- **[tilley-agency-readiness](./skills/tilley-agency-readiness/SKILL.md)**: Producer data readiness for the signed-in agent's agency: acres, budget and scenario flags, premium, and note counts.
- **[tilley-agency-summary](./skills/tilley-agency-summary/SKILL.md)**: Agency dashboard totals: producer count, planted acres, base acres, and agent count.
- **[tilley-agency-notes](./skills/tilley-agency-notes/SKILL.md)**: Read shared producer notes. Reading leaves them unread. This server does not write notes or mark them read.
- **[tilley-agency-clients](./skills/tilley-agency-clients/SKILL.md)**: Resolve a client on the agency book with `client_search`. No second client-list tool.
- **[tilley-agency-producer-budget](./skills/tilley-agency-producer-budget/SKILL.md)**: One producer's enterprise budget from the existing budget search tools.
- **[tilley-agency-producer-insurance](./skills/tilley-agency-producer-insurance/SKILL.md)**: One producer's plans, claims, and scenarios from the existing insurance search tools.
- **[tilley-farm](./skills/tilley-farm/SKILL.md)**: Farms, fields, tracts, crops, base acres, and yield history (APH). One search per layer: farms, then fields, then crops, history, and base acres.
- **[tilley-marketing](./skills/tilley-marketing/SKILL.md)**: Crop profiles, grain sales, buyers, and position summary. Sale category stays as the row returned it (cash, HTA, basis, futures, OTC).
- **[tilley-insurance](./skills/tilley-insurance/SKILL.md)**: The producer's plans, claims, scenarios, and stress tests, plus RMA summary of business.
- **[tilley-rma-dates](./skills/tilley-rma-dates/SKILL.md)**: RMA insurance calendar: sales closing, planting, and end of insurance.
- **[tilley-rma-offers](./skills/tilley-rma-offers/SKILL.md)**: Public RMA offers and coverage levels for a county and crop.
- **[tilley-futures](./skills/tilley-futures/SKILL.md)**: Futures board last and close for the projected and harvest contracts. One snapshot, not a trend.
- **[tilley-scn](./skills/tilley-scn/SKILL.md)**: Soybean cyst nematode yield loss and profit loss. Price comes from `futures`.
- **[tilley-financial-interview](./skills/tilley-financial-interview/SKILL.md)**: Financial-statement interview in the same schedule order as the web: cash through real estate, then confirmation.
- **[tilley-inbox](./skills/tilley-inbox/SKILL.md)**: ToTilley inbox on the financial documents page: file name, message, created date, and attachment download.
- **[tilley-arc-plc](./skills/tilley-arc-plc/SKILL.md)**: Program elections, base acres, county yield overrides, and the ARC-CO / PLC payment model.
- **[tilley-budget](./skills/tilley-budget/SKILL.md)**: Enterprise budget, cost of production, line items, and line-item details. Asks before any budget write.
- **[extract-pdf](./skills/extract-pdf/SKILL.md)**: PDF selectable text to a page-preserving Markdown transcript.
- **[extract-word-docx](./skills/extract-word-docx/SKILL.md)**: Word DOCX body to Markdown, with local OCR for embedded images.
- **[extract-excel](./skills/extract-excel/SKILL.md)**: Excel workbook to TSV (data) or one Markdown file per sheet (notes).

## The grounding rule

Each skill carries the same contract:

1. **Allowed sources**: Tilley MCP tool output from this session, and files already in the user's repository.
2. **Figures**: acres, yields, prices, elections, and ids appear in the answer only after a tool returned them. Name the tool.
3. **Empty results**: "nothing matched those filters" is a valid answer.
4. **Lookups**: call `get_lookup_options` before any filter on commodity, type, practice, state, or county, and pass a returned value exactly. County lookup needs the full state name from `lookup=state_name`.
5. **Scope**: a signed-in producer omits `producer_token` and `agent_token`. An agent or broker gets each client's `producer_token` from `client_search` and passes it; only the whole-book tools listed in `tilley-clients`, plus `agency_producers_search`, `agency_producers_summary_search`, and `producer_note_search`, accept it omitted. Leave `agent_token` unset. Never send an empty string. There is no `agency_id` argument on those agency tools.
6. **Missing server**: if the Tilley tools are absent, stop and add [the MCP server](#add-the-tilley-mcp). Do not answer a farm question from memory.

`search_web` on the producer server is for public pages. It is not a source for the user's acres, sales, or elections.

## Other producer tools

These live on `https://mcp.farmtilley.com/` and have no skill of their own yet.

| Area | Tools |
| --- | --- |
| Documents | `document_search`, `document_dictionary_search`, `document_content_search`, `document_document_get_content`, `document_file_get_link`, `document_transform_base_acres` |
| Mail to yourself | `send_email_get_my_address`, `send_email_send` |
| Account | `member_select` |
| Helpers | `get_lookup_options`, `util_new_guid`, `code_interpreter` |

Farm, insurance, and marketing create/update tools are not advertised. Budget `*_update` tools are, and `tilley-budget` asks before it calls one.

## OpenAI plugin zip

Root `plugin.json` and `mcp.json` are the ChatGPT / Codex directory package. MCP URL is `https://mcp.farmtilley.com/` (root `POST /`, not `/mcp`). Auth is OAuth DCR. OpenAI requires `authorizationUrl`, `tokenUrl`, and `registrationUrl` in `mcp.json` under `extensions["com.openai"].auth`, even though the server publishes them at `/.well-known/oauth-authorization-server`. They are `https://mcp.farmtilley.com/oauth/authorize`, `/oauth/token`, and `/oauth/register`. Keep them equal to that metadata. Also declare `resource` and `authorizationServerBase` (both `https://mcp.farmtilley.com/`), plus `baseScopes` (`[]`) and `oidcEnabled` (`false`). Use only fields in the [OAuth configuration reference](https://developers.openai.com/plugins/build/plugins). `scopesSupported`, `tokenEndpointAuthMethodsSupported`, and `authorizationResponseIssParameterSupported` are not documented there: declaring them made OpenAI reject 1.0.7 ("Plugin-level test_cases require exactly one MCP server"). Those three show as Removed in the staged diff because they come from the server metadata, and that is expected.

**Bump `version` in `plugin.json` (patch) on every build you upload, and commit it.** OpenAI rejects an upload whose `version` equals the published one ("Plugin version is already published"). Read the published version from the last upload, then set the next one.

Build with [docs/build-openai-plugin.ps1](./docs/build-openai-plugin.ps1). It checks that `mcp.json` declares every OAuth field above, packs `plugin.json`, `mcp.json`, `skills/`, and `assets/` with `tar -a` (forward-slash entry names; `Compress-Archive` writes backslashes, so do not use it), and fails if `assets/logo.png`, `assets/icon.png`, or either JSON file is missing from the zip. It warns on uncommitted package files and prints the version to compare with the published one.

```powershell
powershell -File docs/build-openai-plugin.ps1 -Bump
```

`-Bump` raises the patch `version` in `plugin.json` before it builds. Use it for every upload attempt, including after OpenAI rejects a package: a rejected upload may still reserve its version, so rebuild with `-Bump` rather than reusing the number. Drop `-Bump` only to re-pack without uploading. Commit `plugin.json` and `mcp.json` after each build.

Upload failures seen so far:

| Message | Cause | Fix |
| --- | --- | --- |
| Plugin version is already published | `version` not raised | Rebuild with `-Bump` |
| Plugin-level test_cases require exactly one MCP server | `mcp.json` auth had undocumented fields (`scopesSupported` and similar), so the server was not read | Keep only documented auth fields (the script enforces this) |

The sibling `tilley-mcp-web.csproj` target `BundleOpenAiPlugin` is a second builder. Prefer the script.

Upload `tilley-openai-plugin.zip` at https://platform.openai.com/plugins as **With MCP**.

After the upload, read the **Staged update** diff. A row marked **Removed** is a setting the live plugin has and `mcp.json` lacks (field list: [OAuth configuration reference](https://developers.openai.com/plugins/build/plugins)). Declare the ones that matter, bump `version`, rebuild, and upload again. Expect Removed only for `scopesSupported`, `tokenEndpointAuthMethodsSupported`, and `authorizationResponseIssParameterSupported`.

To smoke-test the OAuth endpoints, register a client at `POST /oauth/register`, then call `GET /oauth/authorize` with its `client_id`, a `redirect_uri` it registered, `response_type=code`, and a PKCE `code_challenge` with `code_challenge_method=S256`. A `302` to the Cognito hosted UI means it works. A bare authorize URL without those parameters returns `400 invalid_request` by design, so it is not an outage.

## Claude plugin zip

Separate object from the skills archive and from the OpenAI zip. Build with [docs/build-claude-plugin.ps1](./docs/build-claude-plugin.ps1) (fetches `origin/main`). S3 key and directory steps: [docs/claude-plugin.md](./docs/claude-plugin.md).

## Repository layout

```
plugin.json            OpenAI / Agent Plugins manifest
mcp.json               OpenAI remote Tilley MCP (OAuth DCR)
.mcp.json              Claude plugin MCP URL
skills/
  tilley-clients/
    SKILL.md
    agents/openai.yaml
  tilley-agency-readiness/
  tilley-agency-summary/
  tilley-agency-notes/
  tilley-agency-clients/
  tilley-agency-producer-budget/
  tilley-agency-producer-insurance/
  tilley-farm/
  tilley-marketing/
  tilley-insurance/
  tilley-rma-dates/
  tilley-rma-offers/
  tilley-futures/
  tilley-scn/
  tilley-financial-interview/
  tilley-inbox/
  tilley-arc-plc/
  tilley-budget/
  extract-pdf/
  extract-word-docx/
  extract-excel/
.claude-plugin/
  plugin.json          Claude Code plugin manifest
  marketplace.json     this repo as its own marketplace
AGENTS.md              conventions for agents editing this repo
```
