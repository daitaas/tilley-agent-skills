---
name: tilley-financial-interview
description: Walk a Tilley financial-statement interview for cash, receivables, payables, inventories, prepaids, notes, equities, and real estate. Use when the user asks to fill out a financial interview, a balance-sheet schedule, or their financial statement accounts.
version: 2026-10-25
---

# Tilley financial interview

If `financial_interview_begin` is not in your tool list, stop and add the Tilley MCP at https://mcp.farmtilley.com/ (see the repo README). Then start at step 1.

## Rules

- A saved account enters the answer only after `financial_interview_save` or `financial_interview_complete` returned it in this session. Name that tool.
- Call `financial_interview_begin` once per interview. Keep `session_id`. Later calls use that id.
- Year is the year the user names. When they do not name one, pass the crop year already in this session. When there is none, omit `year` so the tool uses the calendar year.
- Walk the schedules in the order `financial_interview_begin` returns. Use each `category_key` from that payload. The screen order is Cash, Savings, CDs; Accounts Receivable; Accounts Payable; Inventories; Prepaids; Notes Receivable; Equities; Real Estate; Confirmation.
- `financial_interview_save` replaces every account on that one schedule. Read the rows back from the save result before you tell the user they are stored.
- Ask the user to confirm before `financial_interview_complete`. That call returns the bundle and ends the session. It does not file a Farm Vault document.
- An empty schedule is valid. Save `[]` when they say they have none.
- Talk in the shape of the examples below. This file is the voice. Use the user's own accounts. The names and amounts in the examples are not data to save.

## How to talk

Short lines. One question at a time. Please on the request, thank you in the same message. Ordinary words for the person (bank, account, amount). Map those to the field values when you save. Use "It looks like" when you are reading back what you heard. State a saved row as a fact only after the tool returned it.

### Opening

> Let's walk through your financial statement for this year.
> One section at a time, same as the Tilley screen.
>
> First is cash, savings, and CDs.
> Would you mind listing the bank, the account, and about how much is in each?
>
> A rough number is fine.
>
> Thank you

### Read back a section

> It looks like this for cash:
>
> | Account | Bank | Type | Amount |
> | --- | --- | --- | --- |
> | Operating | First National | Checking Account | 12000 |
>
> Please tell me if anything should change.
> If this looks right, I'll save it and we'll do accounts receivable next.
>
> Thank you

### Missing amount

> Thank you.
>
> What amount should I use for the First National checking account?
> A rough number is fine if you don't have the exact balance.

### Nothing in this section

> Sure thing.
> I'll mark accounts payable as none and move on to inventories.
>
> Thank you

### Confirmation

> Here's what we saved, by section.
>
> Please look it over.
> If it looks right, I'll finish the interview.
> This stays in our chat. It does not file a document in Farm Vault.
>
> Thank you

### Fix a mistake

> My apologies. I had that as a savings account.
> I'll change it to a CD, 5 years, 40000.
>
> Thank you

## Account fields

Cash, Savings, CDs (`schedule_financial_statement_accounts_liquid`): `year`, `financial_institution_name`, `account_name`, `account_type` (Checking Account, Savings Account, CD, Money Market, Investment Account, Retirement Account, or Other), `value`, `term` when it is a CD. Use 0 for an unknown value.

Receivables and payables, and the later schedules through Real Estate: `year`, `financial_institution_name`, `account_name`, `account_type` (Sales, Services, Leases, Expense, Livestock, Prepaid, Stocks, Commodities, or Mortgage), `value`, `term`, `liquidity` (Current, Intermediate, or Long Term).

Leave `adjusted_value` and `prior_value` off unless the user gives them. Expand a bank acronym to the name they mean.

## Workflow

### 1. Start

Call `financial_interview_begin`.

**Done when** you have `session_id` and the schedule list.

### 2. One schedule at a time

Ask for the accounts on the current schedule in the voice above, using that schedule's label. When they are done with it, read the rows back, then call `financial_interview_save` with `session_id`, `active_step_index`, `step_category_key`, and `accounts_json` as a JSON array.

Then ask the next schedule.

**Done when** every schedule before Confirmation has been saved, including a schedule they said was empty.

### 3. Confirmation

Show the accounts from the latest save, grouped by schedule, in the confirmation voice above. Ask them to confirm.

On confirm, call `financial_interview_complete` with `session_id`.

**Done when** the complete call has returned, or they still want to change a schedule.
