---
name: tilley-agency-notes
description: Use when the user asks to read shared producer notes, catch up on notes, or see open or resolved notes for the agency. Reading does not mark a note read.
version: 2026-12-14
---

# Agency shared notes

If `producer_note_search` is not in your tool list, stop and add the Tilley MCP at https://mcp.farmtilley.com/ (see the repo README). Then start at step 1.

## Rules

- Farm, sale, insurance, budget, and program figures come from Tilley MCP output in the current session. A note, name, or status enters the answer only after a Tilley tool returned it in this session. Name that tool.
- An empty result means nothing matched those filters.
- Leave `agent_token` unset. The server uses the signed-in agent's own token. Never send `""`. There is no `agency_id` argument.
- `producer_note_search` leaves `Is_read` unchanged. Notes are written in the Tilley app, or by Tilley staff. This server has no note-write tool and no mark-read tool.
- Returned fields are `Producer_name`, `Crop_year`, `Author_name`, `Owner_name`, `Note_text`, `Is_action_needed`, and `Is_read`. `Author_name` is Tilley when Tilley wrote the note. `Owner_name` is Tilley Client Services when that is the owner. `Is_action_needed` true means open. False means resolved. `Is_read` false means unread.

## Workflow

### 1. Search

Call `producer_note_search`. Optional filters:

| They asked about | Pass |
| --- | --- |
| One producer | `producer_token` from `client_search` or `agency_producers_search` |
| One crop year | `crop_year` |
| Open notes only | `is_action_needed` true |
| Resolved notes only | `is_action_needed` false |
| The latest few | `top` (the dashboard uses 2) |

Omit a filter to leave it open. Newest notes come first.

**Done when** the notes that match are in hand, or the search returned nothing.

### 2. Answer

For each note, give `Producer_name`, `Crop_year`, `Author_name`, `Owner_name`, whether `Is_action_needed` is open, whether `Is_read` is unread, and `Note_text`. Unread stays unread after this read.

**Done when** every note in the answer came from `producer_note_search` in this session, and no write was attempted.
