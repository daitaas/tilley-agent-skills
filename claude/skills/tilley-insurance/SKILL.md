---
name: tilley-insurance
description: Look up the producer's crop insurance in Tilley, plans, claims, scenarios, stress tests, and RMA summary of business. Use when the user asks about their coverage, premiums on a saved plan, claims, or county loss experience.
version: 2026-10-25
---

# Tilley insurance

If `insurance_insurance_plan_search` is not in your tool list, tell the user the Tilley connector is not connected, and stop. Do not answer from memory.

## Rules

- A coverage, premium, claim, or loss figure enters the answer only after a Tilley tool returned it in this session. Name that tool.
- An empty result means nothing matched those filters.
- Producer records and public RMA reference data are different. Say which one you used.
- When a commodity, type, practice, state, or county filter needs the DATANAC spelling, `get_lookup_options` lists those values. Pass a returned value exactly.
- Signed-in producer: omit `producer_token` and `agent_token`. Agent or broker: pass the client's `producer_token` from `client_search` (see `tilley-clients`) and leave `agent_token` unset. Never send `""`.
- `insurance_insurance_plan_search` needs `crop_year`, or `insurance_scenario_id` for one saved scenario's plans. Its location filters work only as a full set (state, county, commodity, type, practice) or not at all. Without a scenario id, pass `status` active for the coverage in force; otherwise draft what-if scenarios are mixed in.
- `insurance_stress_test_result_search` requires `insurance_scenario_id` and errors without it. Get the id from `insurance_insurance_scenario_select`. If the user has no saved scenario, say there are no stress-test results to show. Do not guess an id.
- Plans appear only for practices in that year's Active Enterprise Budget. Before saying the producer has no coverage, check `budget_enterprise_budget_search` for an Active budget that year.
- Insurance create and update tools are not on this server. Say so if the user asks to change a plan or scenario.

## Workflow

### 1. Producer records, public RMA, or both

| They asked about | Call |
| --- | --- |
| Their plans | `insurance_insurance_plan_search` with `crop_year` |
| Plans in one saved scenario | `insurance_insurance_scenario_select`, then `insurance_insurance_plan_search` with that row's `id` as `insurance_scenario_id` |
| Claims on a plan | `insurance_insurance_plan_claim_search` |
| Scenarios they saved | `insurance_insurance_scenario_select` |
| Stress-test results | `insurance_insurance_scenario_select` first, then `insurance_stress_test_result_search` with that row's `id` as `insurance_scenario_id` |
| RMA insurance offers for a crop and county (RMA system data, not stored for the producer) | `insurance_insurance_offer_select` with `reinsurance_year`, `commodity_name`, and `county_name` (see `tilley-rma-offers`) |
| County or state loss experience for one year | `rma_summary_of_business_by_year` |
| Loss experience across years | `rma_summary_of_business` |
| Cause of loss for one year | `rma_summary_of_business_cause_of_loss_by_year` |
| Cause of loss across years | `rma_summary_of_business_cause_of_loss` |

**Done when** each part of the question has a tool result, labeled producer or RMA.

### 2. Answer

Separate "your Tilley records" from "RMA reference". Put the tool name beside each block.

The farm the policy sits on belongs to `tilley-farm`. Sales closing and other RMA dates belong to `tilley-rma-dates`. Public offers and coverage levels belong to `tilley-rma-offers`.

**Done when** every number in the answer came from a tool result in this session.
