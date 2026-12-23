---
name: tilley-marketing
description: Look up grain marketing in Tilley, crop profiles, sales and contracts, buyers, and position summary. Use when the user asks about cash sales, HTA, basis, their futures contracts, buyers, or how much of the crop is sold.
version: 2026-11-02
---

# Tilley marketing

If `marketing_position_summary_search` is not in your tool list, tell the user the Tilley connector is not connected, and stop. Do not answer from memory.

## Rules

- A sale, bushel, price, or position figure enters the answer only after a Tilley tool returned it in this session. Name that tool.
- An empty result means nothing matched those filters.
- Keep the sale category the row returned: cash, HTA, basis, futures, or OTC. Do not relabel one category as another.
- When a `commodity_name` filter needs the DATANAC spelling, `get_lookup_options` lists those values. Pass a returned value exactly.
- Signed-in producer: omit `producer_token` and `agent_token`. Agent or broker: pass the client's `producer_token` from `client_search` (see `tilley-clients`) and leave `agent_token` unset. Never send `""`.
- `marketing_position_summary_search` takes production from the Active Enterprise Budget. Blank production means no Active budget for that year, not zero bushels.
- Sale, buyer, and crop-profile create/update tools are not on this server. Say so if the user asks to book or edit a sale.
- A board quote belongs to `tilley-futures`. A sale category named futures is the producer's contract, not that quote.

## Workflow

### 1. Pick the question

| They asked about | Call |
| --- | --- |
| What is sold, or the position | `marketing_position_summary_search` with the marketing year, then `marketing_position_summary_sales_by_category_search` |
| Individual contracts for one producer | `marketing_sale_select` |
| Sales across an agent's book | `marketing_sale_search` (see `tilley-clients`) |
| Buyers | `marketing_buyer_search` |
| Crop profiles | `marketing_crop_profile_search`, then `marketing_crop_profile_select` for full rows |
| Their own transaction history | `marketing_user_transaction_history_search` |
| Brokerage trades waiting to be posted (unposted by default) | `marketing_market_transaction_history_search` |
`marketing_position_summary_search` needs the marketing year.

**Done when** the matching tool has returned, or you have told the user the year is missing.

### 2. Answer

Lead with the marketing year and commodity. Show bushels and prices by the category on the row. Put the tool name beside each block.

Farm acres belong to `tilley-farm`. The enterprise budget belongs to `tilley-budget`.

**Done when** every number in the answer came from a tool result in this session, and no sale was relabeled.
