---
name: tilley-farm
description: Look up a producer's farms, fields, tracts, crops, base acres, and yield history in Tilley. Use when the user asks about farms, fields, acres planted, crops on a farm, APH, or base acres.
version: 2026-10-25
---

# Tilley farms

If `farms_producer_farm_search` is not in your tool list, stop and add the Tilley MCP at https://mcp.farmtilley.com/ (see the repo README). Then start at step 1.

## Rules

- A farm fact enters the answer only after a Tilley tool returned it in this session. Name that tool.
- An empty result means nothing matched those filters.
- Call `get_lookup_options` before filtering on `commodity_name`, `type_name`, `practice_name`, state, or county. Pass a value from that list exactly. County lookup requires `state_name` from `lookup=state_name`. Farm tools name the same strings `location_state_name` and `location_county_name`.
- Signed-in producer: omit `producer_token` and `agent_token`. Agent or broker: pass the client's `producer_token` from `client_search` (see `tilley-clients`) and leave `agent_token` unset. Never send `""`.
- `farms_*_search` is the short list. `vault_*_select` is the full row. Search first. Select when the user needs columns the search left out.
- `farms_producer_farm_field_crop_search` matches nothing when `commodity_name` or `producer_farm_field_id` is sent without `crop_year`.
- Farm create and update tools are not on this server. Say so if the user asks to edit a farm.

## Workflow

### 1. Farms

Call `farms_producer_farm_search`. Keep `producer_farm_id` from each row. Fields and base acres hang off that id.

**Done when** you have the farm ids, or the search returned no rows.

### 2. The layer they asked for

| They asked about | Call |
| --- | --- |
| The farm list, or FSA identifiers | `vault_producer_farm_select` |
| Fields or tracts | `farms_producer_farm_field_search` with `producer_farm_id`. The row `id` is `producer_farm_field_id` |
| Crops on a field | `farms_producer_farm_field_crop_search` |
| Yield history or APH | `farms_producer_farm_field_crop_history_search` |
| Base acres or PLC yield | `farms_producer_farm_base_acres_search` |

Full rows use the matching `vault_*_select`: `vault_producer_farm_field_select`, `vault_producer_farm_field_crop_select`, `vault_producer_farm_field_crop_history_select`, `vault_producer_farm_base_acres_select`.

**Done when** each asked layer has been searched, or you stopped because the parent id was missing.

### 3. Answer

Lead with the farm and the crop year. List acres, crops, and yields from the rows. Put the tool name beside each block.

ARC/PLC payments belong to `tilley-arc-plc`. Grain sales belong to `tilley-marketing`. Enterprise budgets belong to `tilley-budget`.

**Done when** every number in the answer came from a tool result in this session.
