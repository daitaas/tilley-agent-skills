---
name: tilley-agency-summary
description: Use when the user asks for agency dashboard totals, how many producers, total planted acres, total base acres, or how many agents are in the agency.
version: 2026-12-14
---

# Agency dashboard totals

If `agency_producers_summary_search` is not in your tool list, tell the user the Tilley connector is not connected, and stop. Do not answer from memory.

## Rules

- Farm, sale, insurance, budget, and program figures come from Tilley MCP output in the current session. A count or acre total enters the answer only after a Tilley tool returned it in this session. Name that tool.
- An empty result means nothing matched those filters.
- When a state, county, or commodity filter needs the DATANAC spelling, `get_lookup_options` lists those values. Pass a returned value exactly. County lookup needs the full state name from `lookup=state_name`.
- Leave `agent_token` unset. The server uses the signed-in agent's own token. Never send `""`. There is no `agency_id` argument and no agent filter. Totals always cover the whole book for those filters.
- Do not add readiness rows to recompute these totals.

## Workflow

### 1. Totals

Call `agency_producers_summary_search` with `crop_year`. Add `location_state_name`, `location_county_name`, or `commodity_name` only when the user narrowed the place or the crop.

The tool returns one row: `producer_count`, `planted_acres`, `base_acres`, `agent_count`.

**Done when** that row is in hand, or the search returned nothing.

### 2. Answer

Lead with the crop year, then the four totals. Say which place or crop filter was applied. Per-producer rows are a different question.

**Done when** every number in the answer came from `agency_producers_summary_search` in this session.
