---
name: tilley-budget
description: Look up or update a Tilley enterprise budget, cost of production, line items, and line-item details. Use when the user asks about a budget, cost of production, input costs, or budget line items.
version: 2026-10-25
---

# Tilley budgets

If `budget_enterprise_budget_search` is not in your tool list, tell the user the Tilley connector is not connected, and stop. Do not answer from memory.

## Rules

- A budget figure enters the answer only after a Tilley tool returned it in this session. Name that tool.
- An empty result means nothing matched those filters.
- When a commodity, type, practice, state, or county filter needs the DATANAC spelling, `get_lookup_options` lists those values. Pass a returned value exactly. Budget rows use `state_name` and `county_name` (the farm tools call the same place `location_state_name` and `location_county_name`).
- Signed-in producer: omit `producer_token` and `agent_token` on a search. Agent or broker: pass the client's `producer_token` from `client_search` (see `tilley-clients`) and leave `agent_token` unset on a search. Never send `""`.
- Only an Enterprise Budget with `status` active feeds insurance, marketing, and ARC/PLC.
- Writes: ask the user to confirm the exact change, then call the update with every parameter. `budget_enterprise_budget_update` and `budget_cost_of_production_update` are one flat row each. Null only for a deliberate blank. `budget_line_item_update` and `budget_line_item_detail_update` stay one bulk JSON array each. Do not paste the field list. The tool schema is the input spec. Read that row back with the matching search.
- Write tokens differ from search tokens. All four update tools require `producer_token` as a GUID, even for a signed-in producer. Do not omit it and never send `""`. It is the farmer's `producer_token`, not the user id. Take it from the budget row a search returned, or from `client_search` for an agent or broker. `agent_token` is a GUID or null. Copy it from that same row, or send null when the row has no agent. If you have no GUID for `producer_token`, stop and tell the user instead of guessing.
- New ids: every new row needs its own id from `util_new_guid`. Call it once per new row, including each new object in a line item or line item detail array. Never invent a GUID and never reuse one across rows. On a retry, send the same ids again. To update an existing row, pass the `id` from its search row. A child row (cost of production, line item, detail) carries the parent's id in `budget_id` or `budget_county_practice_id`.

## Workflow

The stack is four levels. Drill down. Do not skip a level to guess an id.

### 1. Enterprise budget

`budget_enterprise_budget_search`. Each row is one year header. The row `id` is `budget_id`.

**Done when** you have `budget_id`, or the search returned no rows.

### 2. Cost of production

`budget_cost_of_production_search` with that `budget_id`. Each row is one practice. The row `id` is `budget_county_practice_id`.

**Done when** you have the practice rows the user asked about.

### 3. Line items, if they asked for costs

`budget_line_item_search` with `budget_county_practice_id`.

`budget_line_item_detail_search` with the same id for the inputs inside a line item.

**Done when** the requested level has been read.

### 4. Answer

Show year, status, then the practice, then line items. Put the tool name beside each block.

Field crops that share the same state, county, commodity, type, and practice belong to `tilley-farm`.

**Done when** every number in the answer came from a tool result in this session, and any write was confirmed, sent with every parameter, and read back.
