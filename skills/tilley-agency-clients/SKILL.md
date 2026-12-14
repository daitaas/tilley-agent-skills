---
name: tilley-agency-clients
description: Use when the user asks which clients are on the agency book, or to resolve a producer name to a producer_token before a per-producer question. client_search already answers this.
version: 2026-12-14
---

# Agency clients

If `client_search` is not in your tool list, stop and add the Tilley MCP at https://mcp.farmtilley.com/ (see the repo README). Then start at step 1.

## Rules

- Farm, sale, insurance, budget, and program figures come from Tilley MCP output in the current session. A client name or token enters the answer only after a Tilley tool returned it in this session. Name that tool.
- An empty result means nothing matched those filters.
- Leave `agent_token` unset. Never send `""`. Never ask the user for a GUID.
- The client list is `client_search`. Do not look for a second client-list tool. Readiness acres, budget flags, and scenario flags are `agency_producers_search`, not this list.

## Workflow

### 1. Clients

Call `client_search` with no arguments. Each row has `producer_description` (name or business name, account number in parentheses) and `producer_token`.

Match a spoken name to one row. If several rows match, list them and stop. If none match, say so.

**Done when** you have the client list, or one `producer_token`, or you know the name did not match.

### 2. Answer

Name the client from `producer_description`. Pass that `producer_token` into the per-producer tool the user actually asked for. A whole-agency acre or note question is not this skill.

**Done when** every client in the answer came from `client_search` in this session.
