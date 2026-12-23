Tilley service skills live in `claude/skills/<name>/SKILL.md`. Local document extractors live in `skills/<name>/SKILL.md`. Keep one folder and one source copy per skill.

Every skill must appear in three places: the `## Skills` list in `README.md` (name linked to its `SKILL.md`, one-line description), the `skills` array in `.claude-plugin/plugin.json`, and its own `agents/openai.yaml` beside `SKILL.md` (`interface.display_name`, `interface.short_description`). Tilley service skills also appear in `claude/README.md` and `claude/.claude-plugin/plugin.json`. Keep scripts and editor instructions outside `claude/`.

Every skill in this repo is model-invoked: omit `disable-model-invocation` from the frontmatter and omit the `policy` block from `agents/openai.yaml`. The `description` stays model-facing and keeps its trigger phrasing ("Use when the user asks...") so auto-invocation fires.

Every skill carries the grounding rule from `README.md`. Farm, sale, insurance, budget, and program figures come from Tilley MCP output in the current session. Change that rule in every skill and in `README.md` together.

Tool names in skills must match the live Tilley MCP (`farms_producer_farm_search`, `get_lookup_options`, `arc_plc_calculate_payments`, and the rest listed in the README). Do not invent tool names. Farm, insurance, and marketing create/update tools are not advertised on the producer server. Budget `*_update` tools are. A skill that writes must ask the user to confirm first.

Each `SKILL.md` stays under 500 lines and self-contained: no `../other-skill/` links. If two skills need the same rule, duplicate the few lines.

No em dashes in prose anywhere in this repo. Rewrite with a comma, colon, period, parentheses, or a conjunction.

Do not commit secrets, tokens, passwords, or client secrets.

The OpenAI publish runbook stages `docs/openai/plugin.json`, `docs/openai/mcp.json`, both skill folders, and `assets/` into the ZIP. Keep the MCP URL `https://mcp.farmtilley.com/` in both OpenAI and Claude configuration. Do not put secrets in any of them. Build the OpenAI ZIP as in the README only when the user names OpenAI or the ChatGPT plugin. Bump and commit the patch `version` in `docs/openai/plugin.json` for each OpenAI upload, because OpenAI rejects a version it already published. A Claude Directory release bumps the version in `claude/.claude-plugin/plugin.json`.

A request to publish the skills zip means the Cognito-gated object `s3://datanac-public-files/agent-skills/tilley-agent-skills.zip` (`git archive` of this repo, profile `zach-agent`, no public-read ACL). The admin pack is `s3://datanac-public-files/agent-skills/tilley-admin-agent-skills.zip`. A request to publish the Claude plugin zip means `s3://datanac-public-files/agent-skills/claude/tilley-plugin.zip`, built as in `docs/claude-plugin.md` (not the git archive).
