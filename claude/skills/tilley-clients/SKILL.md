---
name: tilley-clients
description: Work across an agent's or broker's clients in Tilley. List clients, resolve a client by name, and answer whole-book questions such as marketing position, sales, trades waiting to post, and who plants a crop where. Use when the user is an agent or broker, or asks about my clients, my book, a client by name, which of my farmers, or a risk summary across clients.
version: 2026-11-02
---

# Tilley clients (agents and brokers)

If `client_search` is not in your tool list, tell the user the Tilley connector is not connected, and stop. Do not answer from memory.

## Rules

- A client is a producer linked to this agent by UserGrant. Prefer the word producer in other skills; use client here for the agent book.
- A client, acre, sale, or position figure enters the answer only after a Tilley tool returned it in this session. Name that tool.
- An empty result means nothing matched those filters.
- Never ask the user for a GUID. Resolve a client name to its `producer_token` with `client_search`.
- Leave `agent_token` unset. The server uses the signed-in agent's own token. Never send `""`.
- When a commodity, type, practice, state, or county filter needs the DATANAC spelling, `get_lookup_options` lists those values. Pass a returned value exactly.
- Client record changes (farms, sales, plans, elections) are not on this server. Say so if the user asks to edit a client's records.

## Workflow

### 1. Clients

Call `client_search` with no arguments. Each row has `producer_description` (name or business name, account number in parentheses) and `producer_token`.

If it errors asking for `agent_token`, the user is not an agent. Use the farm, marketing, insurance, budget, or ARC/PLC skill directly and omit `producer_token`.

**Done when** you have the client list, or you know the user is not an agent.

### 2. Whole book or one client

Whole-book tools take no `producer_token` and return rows that carry the producer's name:

| They asked about | Call |
| --- | --- |
| Marketing position or % protected across clients | `marketing_position_summary_search` with the marketing `year` |
| Sales and contracts across clients | `marketing_sale_search`, usually with `crop_year` |
| Brokerage trades waiting to be posted | `marketing_market_transaction_history_search` |
| Which clients plant a crop in a place | `farms_producer_farm_field_crop_search` with `crop_year` and `commodity_name`, state and county optional |

Scope differs. `marketing_sale_search` covers UserGrant clients of this agent only. The other three also count agency mates' producers, so their totals can be larger.

For one client, match the name from step 1, then pass that `producer_token` to the per-producer tool (including `marketing_sale_select` for that producer's contracts). Every tool not in the table above needs it. The farm, marketing, insurance, budget, and ARC/PLC skills name those tools.

**Done when** each part of the question has a tool result, or you stopped on a name that matched no client or several clients.

### 3. Empty results

| Symptom | Likely cause |
| --- | --- |
| A per-producer tool returned nothing | `producer_token` missing, or not this client's |
| `insurance_insurance_plan_search` returned nothing | a partial set of location filters, or that year's Enterprise Budget is not Active |
| `marketing_position_summary_search` shows blank production | that client has no Active Enterprise Budget for the year |
| `farms_producer_farm_field_crop_search` returned nothing | `commodity_name` or `producer_farm_field_id` sent without `crop_year` |
| "Not authorized" for a client | no active grant covers that client for that module |

Report the likely cause. Do not retry with guessed values.

**Done when** every empty result in the answer has a stated cause or is reported as "nothing matched".

### 4. Answer

Name the client, or "all clients", and the year first. For whole-book answers, group by client and say how many clients the rows covered. Put the tool name beside each block.

**Done when** every number in the answer came from a tool result in this session.
