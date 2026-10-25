---
name: tilley-rma-dates
description: Look up the RMA insurance calendar for a county and crop. Use when the user asks about sales closing, the final planting date, the end of insurance, acreage reporting, or any other insurance date.
version: 2026-10-25
---

# Tilley RMA dates

If `insurance_dates` is not in your tool list, stop and add the Tilley MCP at https://mcp.farmtilley.com/ (see the repo README). Then start at step 1.

## Rules

- A date enters the answer only after `insurance_dates` returned it in this session. Name that tool.
- An empty result means nothing matched those filters.
- Call `get_lookup_options` before commodity, state, or county, and pass a returned value exactly. County lookup needs the full state name from `lookup=state_name`.
- `reinsurance_year` is the calendar year unless the user names a different year.
- Pass `commodity_name`, `state_name`, and `county_name`. Leave `type_name`, `practice_name`, and `insurance_plan_name` unset. They do not change this tool's result.
- The producer's own plans, claims, scenarios, and stress tests belong to `tilley-insurance`. Offers and coverage levels belong to `tilley-rma-offers`.

## Workflow

### 1. Load the calendar

Call `insurance_dates` with the year, commodity, state, and county.

**Done when** the tool has returned, or you have asked for the missing commodity, state, or county.

### 2. Answer

Name the date that answers the question (sales closing, final planting, end of insurance, or whichever label is in the payload). Quote the value from the payload.

**Done when** every date in the answer came from this call.
