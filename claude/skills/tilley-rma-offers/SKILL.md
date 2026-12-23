---
name: tilley-rma-offers
description: Look up public RMA insurance offers and coverage levels for a county and crop. Use when the user asks which plans are offered, which practices or types exist, or which coverage levels an offer has.
version: 2026-10-25
---

# Tilley RMA offers

If `rma_adm_insurance_offers` is not in your tool list, tell the user the Tilley connector is not connected, and stop. Do not answer from memory.

## Rules

- An offer or coverage level enters the answer only after a Tilley tool returned it in this session. Name that tool.
- An empty result means nothing matched those filters.
- When commodity, type, practice, state, or county needs the DATANAC spelling, `get_lookup_options` lists those values. Pass a returned value exactly. County lookup needs the full state name from `lookup=state_name`.
- `reinsurance_year` is the calendar year unless the user names a different year.
- These tools return what RMA publishes. A dollar premium, a T-yield, and a county yield trend are not in the result. The producer's saved plans belong to `tilley-insurance`. Insurance dates belong to `tilley-rma-dates`.

## Workflow

### 1. Offers, coverage levels, or both

| They asked about | Call |
| --- | --- |
| Which plans, types, or practices are offered | `rma_adm_insurance_offers` with year, commodity, state, and county. Add `practice_name` or `insurance_plan_name` only when they named one. |
| Coverage levels for an offer | `rma_adm_insurance_coverage_levels` with year, commodity, state, and county. Add `type_name`, `practice_name`, or `insurance_plan_name` only when they named one. |

Call both when they ask what they can buy and at what coverage.

**Done when** each part of the question has a tool result, or you have asked for the missing commodity, state, or county.

### 2. Answer

List plan, type, and practice from the offer rows. List coverage levels from the coverage tool. Say these are public RMA offers, not the producer's policy.

**Done when** every plan and coverage level in the answer came from a tool result in this session.
