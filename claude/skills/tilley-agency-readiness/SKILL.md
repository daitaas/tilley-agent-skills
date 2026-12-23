---
name: tilley-agency-readiness
description: Use when the user asks for the agency readiness picture, producer data readiness, who has a budget or insurance scenario, planted or base acres across the agency, or unread notes on the readiness grid.
version: 2026-12-14
---

# Agency producer data readiness

If `agency_producers_search` is not in your tool list, tell the user the Tilley connector is not connected, and stop. Do not answer from memory.

## Rules

- Farm, sale, insurance, budget, and program figures come from Tilley MCP output in the current session. An acre, premium, count, or note flag enters the answer only after a Tilley tool returned it in this session. Name that tool.
- An empty result means nothing matched those filters.
- When a state, county, or commodity filter needs the DATANAC spelling, `get_lookup_options` lists those values. Pass a returned value exactly. County lookup needs the full state name from `lookup=state_name`.
- Leave `agent_token` unset. The server uses the signed-in agent's own token. A different agent token does not widen the book. Never send `""`. There is no `agency_id` argument.
- Omit `producer_token`. This tool is the agency book. `filter_agent_token` only limits the grid to one agent inside that book.
- `has_active_budget` and `has_active_scenario` are yes/no flags. Budget lines and insurance plans are separate tools.

## Workflow

### 1. Readiness rows

Call `agency_producers_search` with `crop_year`. Add `location_state_name`, `location_county_name`, or `commodity_name` only after lookup. Add `filter_agent_token` only when the user named one agent in the agency.

Each row is one producer: name, agent, county, state, `planted_acres`, `base_acres`, `has_active_budget`, `has_active_scenario`, `premium_amount`, `note_count`, `has_unread_note`, and `producer_token`.

**Done when** the rows for that year and those filters are in hand, or the search returned nothing.

### 2. Answer

Lead with the crop year and how many producers the rows cover. Right-align the story around acres and premium. Say when a producer has no active budget or no active scenario. A note count with `has_unread_note` true means unread notes exist. This search does not mark them read.

**Done when** every number in the answer came from `agency_producers_search` in this session.
