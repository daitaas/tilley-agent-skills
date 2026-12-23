---
name: tilley-futures
description: Look up the futures board for a commodity and county. Use when the user asks the board price, the current close, the last trade, or the price trend for corn, soybeans, or another commodity.
version: 2026-10-25
---

# Tilley futures

If `futures` is not in your tool list, tell the user the Tilley connector is not connected, and stop. Do not answer from memory.

## Rules

- A price enters the answer only after `futures` returned it in this session. Name that tool.
- An empty result means nothing matched those filters.
- When commodity, state, or county needs the DATANAC spelling, `get_lookup_options` lists those values. Pass a returned value exactly. County lookup needs the full state name from `lookup=state_name`.
- `symbol_year` is the calendar year unless the user names a different year.
- Pass `commodity_name`, `location_state_name`, and `location_county_name`. Leave `type_name` and `practice_name` unset unless the user named them.
- The result is one snapshot for the projected contract and one for the harvest contract. Report last, close, symbol, and trade timestamp for each. A rise or fall across days is not in the result. Say so when they asked for a trend.
- The producer's sales and position belong to `tilley-marketing`. A sale category named futures is their contract, not this quote.

## Workflow

### 1. Load the board

Call `futures` with the year, commodity, state, and county.

**Done when** the tool has returned, or you have asked for the missing commodity, state, or county.

### 2. Answer

Label projected and harvest separately. For each, give the symbol, last, close, and trade timestamp from that row.

**Done when** every price in the answer came from this call, and a trend question was answered as a single snapshot.
