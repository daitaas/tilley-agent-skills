---
name: tilley-agency-producer-insurance
description: Use when the user asks for one producer's insurance plans, premium detail, claims, or scenarios from the agency book. The insurance search tools already answer this.
version: 2026-12-14
---

# One producer's insurance

If `insurance_insurance_plan_search` is not in your tool list, tell the user the Tilley connector is not connected, and stop. Do not answer from memory.

## Rules

- Farm, sale, insurance, budget, and program figures come from Tilley MCP output in the current session. A coverage, premium, or claim figure enters the answer only after a Tilley tool returned it in this session. Name that tool.
- An empty result means nothing matched those filters.
- When a commodity, type, practice, state, or county filter needs the DATANAC spelling, `get_lookup_options` lists those values. Pass a returned value exactly.
- Leave `agent_token` unset. Never send `""`. Pass the client's `producer_token`.
- `premium_amount` and `has_active_scenario` on a readiness row are the stored total and a yes/no flag. Plan rows, claims, and scenarios come from the insurance tools. There is no second insurance tool for the agency grid.
- Insurance create and update tools are not on this server. Say so if the user asks to change a plan or scenario.

## Workflow

### 1. Producer

Use a `producer_token` already returned in this session by `client_search` or `agency_producers_search`. If you only have a name, call `client_search` and match one row. If several match, list them and stop.

**Done when** you have one `producer_token`.

### 2. Insurance

| They asked about | Call |
| --- | --- |
| Their plans | `insurance_insurance_plan_search` with `producer_token`, `crop_year`, and `status` active |
| Plans in one saved scenario | `insurance_insurance_scenario_select`, then `insurance_insurance_plan_search` with that row's `id` as `insurance_scenario_id` |
| Claims on a plan | `insurance_insurance_plan_claim_search` |
| Scenarios they saved | `insurance_insurance_scenario_select` |
| Stress-test results | `insurance_insurance_scenario_select` first, then `insurance_stress_test_result_search` with `producer_token` and that row's `id` as `insurance_scenario_id` |

`insurance_stress_test_result_search` requires `insurance_scenario_id` and errors without it. If the producer has no saved scenario, say there are no stress-test results to show. Do not guess an id.

`insurance_insurance_plan_search` location filters work only as a full set (state, county, commodity, type, practice) or not at all. Plans appear only for practices in that year's Active Enterprise Budget.

**Done when** each part of the question has a tool result, or the search returned nothing.

### 3. Answer

Name the producer and the year. Separate the readiness total, when you already have it, from the plan rows. Put the tool name beside each block.

**Done when** every insurance number came from an insurance tool in this session.
