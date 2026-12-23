---
name: tilley-agency-producer-budget
description: Use when the user asks for one producer's enterprise budget, cost of production, or budget line items from the agency book. The budget search tools already answer this.
version: 2026-12-14
---

# One producer's budget

If `budget_enterprise_budget_search` is not in your tool list, tell the user the Tilley connector is not connected, and stop. Do not answer from memory.

## Rules

- Farm, sale, insurance, budget, and program figures come from Tilley MCP output in the current session. A budget figure enters the answer only after a Tilley tool returned it in this session. Name that tool.
- An empty result means nothing matched those filters.
- When a commodity, type, practice, state, or county filter needs the DATANAC spelling, `get_lookup_options` lists those values. Pass a returned value exactly. Budget rows use `state_name` and `county_name`.
- Leave `agent_token` unset. Never send `""`. Pass the client's `producer_token`.
- `has_active_budget` on a readiness row is only yes or no. It is not the budget. There is no agency-wide budget tool.
- Writes exist on the budget tools. Ask the user to confirm the exact change before any `*_update` call.

## Workflow

### 1. Producer

Use a `producer_token` already returned in this session by `client_search` or `agency_producers_search`. If you only have a name, call `client_search` and match one row. If several match, list them and stop.

**Done when** you have one `producer_token`.

### 2. Budget

Call `budget_enterprise_budget_search` with that `producer_token` and the year. The row `id` is `budget_id`.

`budget_cost_of_production_search` with that `budget_id` for one practice. The row `id` is `budget_county_practice_id`.

`budget_line_item_search` and `budget_line_item_detail_search` with `budget_county_practice_id` when they asked for costs or inputs.

Only an Enterprise Budget with `status` active feeds insurance, marketing, and ARC/PLC.

**Done when** the requested level has been read, or the search returned nothing.

### 3. Answer

Show the producer, year, status, then the practice, then line items. Put the tool name beside each block.

**Done when** every budget number came from a budget tool in this session, and any write was confirmed first.
