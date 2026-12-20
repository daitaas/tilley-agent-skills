---
name: tilley-inbox
description: Look up the ToTilley inbox on the financial documents page. Use when the user asks about email sent to ToTilley, an inbox attachment, or a message that arrived at their ToTilley address.
version: 2026-10-25
---

# Tilley inbox

If `emails_search` is not in your tool list, stop and add the Tilley MCP at https://mcp.farmtilley.com/ (see the repo README). Then start at step 1.

## Rules

- A file name, message, date, or download link enters the answer only after a Tilley tool returned it in this session. Name that tool.
- The financial documents page lists every ToTilley row for the producer, newest `create_date` first, with file name, file type, message, and created date. It does not filter by approved.
- `emails_search` returns approved rows when `is_approved` is true and unapproved rows when it is false. Call it both ways and merge on `id`, unless the user asked for only one of those sets.
- Add `dateRangeStart` and `dateRangeEnd` only when the user names a received-date range. Those bounds are calendar days.
- Signed-in producer: omit `producer_token` and `agent_token`. Agent or broker: pass the client's `producer_token` from `client_search` (see `tilley-clients`) and leave `agent_token` unset. Never send `""`.
- A row with `document_url` is an attachment. Download it with `emails_attachment_file_get_link` and that row's `id`. A row without `document_url` is the message. Its text is `content` (the page shows it as the message).
- Farm Vault document files belong to `document_file_get_link`, not this inbox.

## Workflow

### 1. List the inbox

Call `emails_search` for approved rows and again for unapproved rows. Merge on `id`. Sort by `create_date` descending.

**Done when** both calls have returned, or you have reported that the inbox is empty.

### 2. Answer, and open a file when they ask

Show file name, message, and created date. When they ask to open an attachment, call `emails_attachment_file_get_link` with that row's `id` and give them `download_url` and `document_name`.

**Done when** every row and link in the answer came from a tool result in this session.
