# Bayut API via Apify MCP (Claude Desktop & Cursor)

Connect Claude Desktop, Cursor, or any MCP-compatible client to Actor `JEBBiiZaGp1EX33sA` ([Bayut Scraper API](https://apify.com/kotaro001/bayut-com-scraper/api?fpr=kg5c4o)) so the assistant runs structured JSON queries instead of scraping HTML manually.

## Setup Options

1. **Claude Desktop (local stdio server):** Copy [`claude_desktop_config.json`](./claude_desktop_config.json) into your `claude_desktop_config.json` and replace `YOUR_APIFY_TOKEN`.
2. **Cursor (hosted OAuth / Bearer MCP):** Copy [`cursor_mcp.json`](./cursor_mcp.json) into `.cursor/mcp.json` (`https://mcp.apify.com?tools=actors,docs,storage,runs`) and replace `YOUR_APIFY_TOKEN` (or connect via OAuth in Cursor).

## Example Read-Only Prompts

1. `"Run Apify Actor JEBBiiZaGp1EX33sA with listingType='buy', communities=['Dubai Marina', 'JVC'], completionStatus='ready', maxItems=40, then list the top 5 units by lowest vsDldSoldMedianPercent."`
2. `"Call Actor JEBBiiZaGp1EX33sA for off_plan apartments in Dubai Islands and DLRC (maxItems=40) and summarize developerName, handoverDate, and paymentPlanDownPercent."`
3. `"Query Actor JEBBiiZaGp1EX33sA on commercial-rent in Business Bay (maxItems=50), filter out isBusinessCentre == true, and compute median pricePerSqftAed."`

Full 91-column field reference: [Bayut API Docs](https://propdealradar.com/developers/bayut-api) · Store listing: [kotaro001/bayut-com-scraper](https://apify.com/kotaro001/bayut-com-scraper?fpr=kg5c4o).
