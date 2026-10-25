---
name: tilley-insurance
description: Look up crop insurance in Tilley: the producer's plans, claims, scenarios, and stress tests, plus RMA dates, offers, coverage levels, and summary of business. Use when the user asks about insurance, coverage, premiums, claims, or RMA offers.
version: 2026-10-24
---

# Tilley insurance

If `Insurance_InsurancePlan_Search` is not in your tool list, stop and add the Tilley MCP at https://mcp.farmtilley.com/ (see the repo README). Then start at step 1.

## Rules

- A coverage, premium, claim, or loss figure enters the answer only after a Tilley tool returned it in this session. Name that tool.
- An empty result means nothing matched those filters.
- Producer records and public RMA reference data are different. Say which one you used.
- Call `GetLookupOptions` before filtering on commodity, type, practice, state, or county. Pass a value from that list exactly.
- Signed-in producer: omit `producer_token` and `agent_token`. Agent or broker: pass the client's `producer_token` from `Client_Search` (see `tilley-clients`) and leave `agent_token` unset. Never send `""`.
- `Insurance_InsurancePlan_Search` needs `crop_year`, or `insurance_scenario_id` for one saved scenario's plans. Its location filters work only as a full set (state, county, commodity, type, practice) or not at all. Without a scenario id, pass `status` active for the coverage in force; otherwise draft what-if scenarios are mixed in.
- Plans appear only for practices in that year's Active Enterprise Budget. Before saying the producer has no coverage, check `Budget_EnterpriseBudget_Search` for an Active budget that year.
- Insurance create and update tools are not on this server. Say so if the user asks to change a plan or scenario.

## Workflow

### 1. Producer records, public RMA, or both

| They asked about | Call |
| --- | --- |
| Their plans | `Insurance_InsurancePlan_Search` with `crop_year` |
| Plans in one saved scenario | `Insurance_InsuranceScenario_Select`, then `Insurance_InsurancePlan_Search` with that row's `id` as `insurance_scenario_id` |
| Claims on a plan | `Insurance_InsurancePlanClaim_Search` |
| Scenarios they saved | `Insurance_InsuranceScenario_Select` |
| Stress-test results | `Insurance_StressTestResult_Search` |
| Offers stored for them | `Insurance_InsuranceOffer_Select` |
| Sales closing, end of insurance, or other dates | `Insurance_Dates` |
| RMA actuarial offers | `RMA_ADM_Insurance_Offers` |
| Coverage levels for an offer | `RMA_ADM_Insurance_Coverage_Levels` |
| County or state loss experience for one year | `RMA_Summary_of_Business_by_Year` |
| Loss experience across years | `RMA_Summary_of_Business` |
| Cause of loss for one year | `RMA_Summary_of_Business_Cause_of_Loss_by_Year` |
| Cause of loss across years | `RMA_Summary_of_Business_Cause_of_Loss` |

**Done when** each part of the question has a tool result, labeled producer or RMA.

### 2. Answer

Separate "your Tilley records" from "RMA reference". Put the tool name beside each block.

The farm the policy sits on belongs to `tilley-farm`.

**Done when** every number in the answer came from a tool result in this session.
