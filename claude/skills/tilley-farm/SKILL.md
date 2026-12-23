---
name: tilley-farm
description: Look up a producer's farms, fields, tracts, crops, base acres, and yield history in Tilley. Use when the user asks about farms, fields, acres planted, crops on a farm, APH, or base acres.
version: 2026-10-25
---

# Tilley farms

If `farms_producer_farm_search` is not in your tool list, tell the user the Tilley connector is not connected, and stop. Do not answer from memory.

## Rules

- A farm fact enters the answer only after a Tilley tool returned it in this session. Name that tool.
- An empty result means nothing matched those filters.
- When a `commodity_name`, `type_name`, `practice_name`, state, or county filter needs the DATANAC spelling, `get_lookup_options` lists those values. Pass a returned value exactly. County lookup requires `state_name` from `lookup=state_name`. Farm tools name the same strings `location_state_name` and `location_county_name`.
- Signed-in producer: omit `producer_token` and `agent_token`. Agent or broker: pass the client's `producer_token` from `client_search` (see `tilley-clients`) and leave `agent_token` unset. Never send `""`.
- Each search is one layer. A farm row does not include fields or crops. A field row does not include planted crops. A crop row does not include yield history. Base acres are Farm Bill base acres and PLC yield, not planted acres.
- Ids: every search row carries its own `id`. When you read or update the same entity, use that row's `id`. When you search a child layer (fields, base acres), pass the parent farm row's `id` as `producer_farm_id`. For crops on a field, pass the field row's `id` as `producer_farm_field_id`. The child rows then carry that parent id in their own `producer_farm_id` or `producer_farm_field_id` column.
- `farms_producer_farm_field_crop_search` matches nothing when `commodity_name` or `producer_farm_field_id` is sent without `crop_year`.
- Farm create and update tools are not on this server. Say so if the user asks to edit a farm.

## Workflow

### 1. Farms

Call `farms_producer_farm_search`. Keep the `id` of each row. That `id` is the farm's own id, and it is the `producer_farm_id` you pass to search its fields and base acres.

**Done when** you have the farm ids, or the search returned no rows.

### 2. The layer they asked for

| They asked about | Call |
| --- | --- |
| The farm list, FSA farm number, or location | `farms_producer_farm_search`. Keep each row's `id` |
| Fields or tracts | `farms_producer_farm_field_search` with the farm row's `id` as `producer_farm_id`. Each field row's own `id` is the `producer_farm_field_id` for its crops |
| Crops on a field | `farms_producer_farm_field_crop_search` with the field row's `id` as `producer_farm_field_id`, plus `crop_year` |
| Yield history or APH | `farms_producer_farm_field_crop_history_search` |
| Base acres or PLC yield | `farms_producer_farm_base_acres_search` |

**Done when** each asked layer has been searched, or you stopped because the parent id was missing.

### 3. Answer

Lead with the farm and the crop year. List acres, crops, and yields from the rows. Put the tool name beside each block.

ARC/PLC payments belong to `tilley-arc-plc`. Grain sales belong to `tilley-marketing`. Enterprise budgets belong to `tilley-budget`.

**Done when** every number in the answer came from a tool result in this session.
