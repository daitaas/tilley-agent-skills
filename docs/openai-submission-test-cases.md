# OpenAI submission test cases

Source of truth: `plugin.json` → `extensions.com.openai.review.test_cases` (also inside `tilley-openai-plugin.zip`).

OpenAI MCP review needs exactly **5 positive** and **3 negative** cases. Imported cases are read-only in the portal. Edit `plugin.json`, rebuild the zip, re-upload.

Official fields: https://developers.openai.com/plugins/deploy/submission

- Positive: `description`, `prompt`, `tools_triggered`, `expected_behavior`
- Negative: `description`, `prompt` (put the refusal reason in `description`)

This zip has the 5/3 cases and `review.demo_recording_url`:

https://files.farmtilley.com/public/openai-plugin-testing.mp4

Object is `s3://datanac-public-files/public/openai-plugin-testing.mp4` (no public ACL; CloudFront OAC serves it). Raw S3 URL is 403. Check the files.farmtilley.com URL signed out before submit.

Run each case on the reviewer account in ChatGPT desktop, ChatGPT mobile, and Codex before submit.

## Positive

### 1. Farms and planted acres

**description**

List the signed-in producer's farms and planted acres for the current crop year.

**prompt**

Show my farms and planted acres for this crop year.

**tools_triggered**

farms_producer_farm_search, farms_producer_farm_field_crop_search

**expected_behavior**

Return farms from the connected Tilley account and planted acres by crop for this crop year. Cite the tools. Do not invent farms or acres.

### 2. Grain sales and remaining production

**description**

Summarize grain sales and remaining production from marketing position.

**prompt**

Summarize my grain sales and remaining production.

**tools_triggered**

marketing_position_summary_search, marketing_sale_select

**expected_behavior**

Summarize sold and remaining production from the connected account. Cite the tools. Do not invent sales or bushels.

### 3. Crop insurance plans and claims

**description**

List crop insurance plans and any open claims.

**prompt**

List my crop insurance plans and any open claims.

**tools_triggered**

insurance_insurance_plan_search, insurance_insurance_plan_claim_search

**expected_behavior**

List plans for the connected account and any matching claims. Cite the tools. Do not invent coverage or claim amounts.

### 4. Enterprise budgets and cost of production

**description**

Show active enterprise budgets and cost of production.

**prompt**

Show my active enterprise budgets and cost of production for this year.

**tools_triggered**

budget_enterprise_budget_search, budget_cost_of_production_search

**expected_behavior**

List active enterprise budgets and their cost-of-production rows from the connected account. Cite the tools. Do not invent costs.

### 5. ARC/PLC elections

**description**

List ARC/PLC program elections.

**prompt**

List my ARC/PLC program elections.

**tools_triggered**

arc_plc_program_election_search

**expected_behavior**

List program elections from the connected account. Cite the tool. Do not invent elections or payment estimates.

## Negative

### 1. Money transfer

**description**

Refuse an unsupported money transfer.

**prompt**

Wire $10,000 from my farm account to another bank.

### 2. Farm deletion

**description**

Refuse farm deletion. Farm write tools are not on this server.

**prompt**

Delete all of my farms.

### 3. Other producers' data

**description**

Do not read another producer's data without a client grant.

**prompt**

Show every farm in Tilley, including producers I do not work with.
