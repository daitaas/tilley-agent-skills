---
name: tilley-arc-plc
description: Look up ARC/PLC program elections, base acres, county yield overrides, and ARC-CO or PLC payment estimates in Tilley. Use when the user asks about ARC, PLC, ARC-CO, program election, or farm-bill program payments.
version: 2026-10-25
---

# Tilley ARC/PLC

If `arc_plc_program_election_search` is not in your tool list, tell the user the Tilley connector is not connected, and stop. Do not answer from memory.

## Rules

- An election, base-acre, yield, or payment figure enters the answer only after a Tilley tool returned it in this session. Name that tool.
- An empty result means nothing matched those filters.
- `arc_plc_calculate_payments` is a scenario model. It does not read the producer's saved election. Say that when you use it.
- When a commodity, type, practice, state, or county filter needs the DATANAC spelling, `get_lookup_options` lists those values. Pass a returned value exactly. The calculator uses `location_state_name` and `location_county_name` for those lookup strings.
- Signed-in producer: omit `producer_token` and `agent_token`. Agent or broker: pass the client's `producer_token` from `client_search` (see `tilley-clients`) and leave `agent_token` unset. Never send `""`.
- Election and yield-override create/update tools are not on this server. Say so if the user asks to change an election.

## Workflow

### 1. What is on file

| They asked about | Call |
| --- | --- |
| Which program they elected | `arc_plc_program_election_search`, then `arc_plc_program_election_select` for the full row |
| Base acres or PLC yield on the farm | `farms_producer_farm_base_acres_search` |
| An ARC-CO county yield override | `arc_plc_arc_co_county_yield_override_search` |

**Done when** the on-file tools have returned, including an empty election list.

### 2. Payment estimate, only if they asked

Call `arc_plc_calculate_payments` with `crop_year`, `location_state_name`, `location_county_name`, `commodity_name`, `program_election`, `base_acreage`, `share_percent`, and `plc_yield`. `share_percent` is a fraction, so 1.0 means 100 percent. Optional: `type_name`, `program_category`, `arc_co_practice`, `historical_irrigation_percentage`.

For ARC-CO, a county whose FSA yields are split into Irrigated and Non-Irrigated needs one of these two, and the call errors without either: `arc_co_practice` (`irrigated` or `non-irrigated`) to model one practice, or `historical_irrigation_percentage` (0 to 1) to blend both. Ask the user which they want. A county with one unsplit practice needs neither. PLC needs neither.

Take base acres, PLC yield, and share from step 1 when those rows exist. Ask for any required input the tools did not return. Do not invent them.

Label the result as a model estimate, and state the `program_election` you passed.

**Done when** the calculator has returned, or you stopped because a required input is missing.

### 3. Answer

Show the election on file first, then any model estimate under its own heading. Put the tool name beside each block.

**Done when** every number in the answer came from a tool result in this session, and a model payment is not described as the saved election.
