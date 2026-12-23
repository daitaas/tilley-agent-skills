---
name: tilley-scn
description: Estimate soybean cyst nematode yield loss and profit loss. Use when the user asks about SCN, soybean cyst nematode, nematode eggs, or how many bushels SCN costs.
version: 2026-10-25
---

# Tilley SCN

If `scn_soybean_risk_calculator` is not in your tool list, tell the user the Tilley connector is not connected, and stop. Do not answer from memory.

## Rules

- A loss figure enters the answer only after `scn_soybean_risk_calculator` returned it in this session. Name that tool. Sand, pH, and the soybean price enter only after the tool that supplied them returned in this session.
- An empty result means nothing matched those filters.
- When state, county, or the Soybeans commodity needs the DATANAC spelling, `get_lookup_options` lists those values. Pass a returned value exactly. County lookup needs the full state name from `lookup=state_name`.
- Ask for egg count (eggs per 100 cc) and expected yield (bu/acre with no SCN). County T-yield is not a tool on this server.
- Sand and pH come from `soil_composition_lookup` after the user picks a formation. Use measured sand and pH when the user already gave them.
- Soybean price always starts with `futures` for Soybeans, the same state and county, and `symbol_year` as the calendar year unless they named a year. Pass `projected_price`. When that value is missing, pass `projected_price_close`. When both are missing, ask for a $/bu price.
- The state table below is a default female index. Pass the state's default `female_index` without asking. You may mention once that they can give their own female index, and never press for one. When the user gives their own, pass that instead. When the state is not in the table, omit `female_index`.
- Always declare the female index you passed (and whether it was the state default or the user's) when you show the report.
- Leave `type_name` and `practice_name` off the `futures` call unless the user named them.
- A named farm's state and county come from `tilley-farm`. Otherwise ask. Do not search farms on your own.

## Default female index by state

| State | Female index |
| --- | --- |
| Arkansas | 54 |
| Delaware | 45 |
| Georgia | 33 |
| Illinois | 30 |
| Indiana | 43 |
| Iowa | 45 |
| Kansas | 25 |
| Kentucky | 32 |
| Maryland | 45 |
| Michigan | 40 |
| Mississippi | 54 |
| Missouri | 56 |
| Nebraska | 35 |
| New Jersey | 2 |
| New York | 2 |
| North Carolina | 45 |
| North Dakota | 14 |
| Ohio | 33 |
| Oklahoma | 2 |
| Ontario | 15 |
| South Dakota | 22 |
| West Virginia | 0 |
| Wisconsin | 23 |

## Workflow

### 1. Place, formation, and the numbers the user has

Confirm state and county. Ask for any missing egg count and expected yield. On the next turn after the county is known, call `soil_composition_lookup` with `state_name` and `county_name` and no `map_unit_name`. Show every formation name from that result and ask which one.

**Done when** the user has a formation, or they have given measured sand and pH, and you have asked for any missing egg count or yield.

### 2. Sand, pH, and price

After they pick a formation, call `soil_composition_lookup` again with that `map_unit_name`. Use `Avg_sand` as `sand_percentage` and `Avg_soil_ph` as `soil_ph`.

Call `futures` for Soybeans in that state and county. `futures` takes `location_state_name` and `location_county_name`. Choose the price in the order in the rules.

**Done when** sand, pH, and a soybean price are numbers from a tool or from the user's answer.

### 3. Calculate

Call `scn_soybean_risk_calculator` with egg count, state, sand, pH, yield, soybean price, and female index.

**Done when** the tool has returned.

### 4. Answer

Report yield-loss percent, bushels lost per acre, and profit loss per acre from the result. Name the formation, the price source (`projected_price`, close, or the user), the female index you passed and whether it was the state default or the user's (or that none was passed), and the egg count, expected yield, sand, and pH used.

**Done when** every loss figure came from this call.
