# FarmTilley Skills

FarmTilley Skills helps farmers, crop insurance agents, and brokers work with their Tilley records in Claude. Ask about planted acres, grain sales, insurance coverage, production budgets, or farm program payments. Agents and brokers can also ask about the producers and records they can access in their agency book.

## Get started

Use the [Tilley connector](https://mcp.farmtilley.com/) and sign in with your Tilley account when Claude prompts you. Try “How many acres of corn did I plant this year?” or “Which of my producers are missing a budget?” For account help, visit [Tilley](https://www.tilleyag.com/).

## Skills

- [tilley-clients](./skills/tilley-clients/SKILL.md): Find clients and answer questions across a client book.
- [tilley-agency-readiness](./skills/tilley-agency-readiness/SKILL.md): Check producer data readiness for the agency.
- [tilley-agency-summary](./skills/tilley-agency-summary/SKILL.md): Look up agency totals for producers, acres, and agents.
- [tilley-agency-notes](./skills/tilley-agency-notes/SKILL.md): Read shared producer notes without changing them.
- [tilley-agency-clients](./skills/tilley-agency-clients/SKILL.md): Find a producer by name in the agency book.
- [tilley-agency-producer-budget](./skills/tilley-agency-producer-budget/SKILL.md): Look up an agency producer’s enterprise budget.
- [tilley-agency-producer-insurance](./skills/tilley-agency-producer-insurance/SKILL.md): Look up an agency producer’s coverage, claims, or scenarios.
- [tilley-farm](./skills/tilley-farm/SKILL.md): Look up farms, fields, planted acres, and yield history.
- [tilley-marketing](./skills/tilley-marketing/SKILL.md): Review grain sales, buyers, contracts, and marketing positions.
- [tilley-insurance](./skills/tilley-insurance/SKILL.md): Review crop insurance plans, claims, and scenarios.
- [tilley-rma-dates](./skills/tilley-rma-dates/SKILL.md): Look up crop insurance deadlines.
- [tilley-rma-offers](./skills/tilley-rma-offers/SKILL.md): Look up available insurance plans and coverage levels by county and crop.
- [tilley-futures](./skills/tilley-futures/SKILL.md): Look up current and closing futures prices.
- [tilley-scn](./skills/tilley-scn/SKILL.md): Estimate soybean cyst nematode yield and profit loss.
- [tilley-financial-interview](./skills/tilley-financial-interview/SKILL.md): Walk through the schedules for a financial statement.
- [tilley-inbox](./skills/tilley-inbox/SKILL.md): Find messages and attachments sent to the ToTilley inbox.
- [tilley-arc-plc](./skills/tilley-arc-plc/SKILL.md): Look up program elections and estimate ARC or PLC payments.
- [tilley-budget](./skills/tilley-budget/SKILL.md): Review or update enterprise budgets and cost of production.

## What the connector can do in your name

After you sign in, Claude can use the Tilley server to act on the account you signed in with. Skills that change anything ask you to confirm first.

- **Send.** `send_email_send` can send an email, with optional attachments, to the signed-in member's own address only. It cannot send to anyone else.
- **Updates or deletes.** These tools can perform updates or deletes:
  - `budget_enterprise_budget_update`
  - `budget_cost_of_production_update`
  - `budget_line_item_update`
  - `budget_line_item_detail_update`
  - `financial_interview_save`

The connector does not pay, publish, or change who can see an account. Farm, insurance, marketing, and ARC/PLC create and update tools are not on this server.

## Data handling

Farm, sale, insurance, budget, and program figures come from Tilley connector output in the current session. Claude uses the connector to access records available to your signed-in account. Skills that can make changes ask for confirmation first.

The plugin connects to one server, `https://mcp.farmtilley.com/`, which Daitaas runs. Claude sends it the search terms and filters for your question. The financial interview also sends the account names and amounts you enter, one section at a time, and keeps them in the interview session. Budget updates send the values you confirm. The plugin contains no scripts or hooks and installs no packages.

See the [Daitaas privacy policy](https://tilleyag.com/privacy-policy) for how Daitaas handles data.
