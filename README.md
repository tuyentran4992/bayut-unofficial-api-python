# Bayut Unofficial API & Scraper (Python + MCP)

**Unofficial Bayut API & Scraper via Apify** for pulling UAE property listings in 91 flat columns with registered 90-day Dubai Land Department (DLD) sold medians, Golden Visa flags, and direct agent contacts.

- **Actor:** [kotaro001/bayut-com-scraper](https://apify.com/kotaro001/bayut-com-scraper?fpr=kg5c4o) (Actor ID: `JEBBiiZaGp1EX33sA`)
- **Full Developer Docs & Schema:** [propdealradar.com/developers/bayut-api](https://propdealradar.com/developers/bayut-api)
- **Pricing:** `$0.55–$0.75/1K` listings (`$0.755/1K` on Free/Starter, `$0.554/1K` on Scale) + `$0` proxy fees. Apify's `$5/mo` Free credit covers up to `6,660` listings.
- **Verification:** Automated daily QA verified (530/530 passing checks) · Active daily monitoring & automated QA.

## Why use this instead of self-hosting a parser

Bayut restricts official XML feeds to licensed UAE brokerages uploading their own stock. Querying Bayut directly via [`JEBBiiZaGp1EX33sA`](https://apify.com/kotaro001/bayut-com-scraper?fpr=kg5c4o) returns flat JSON or CSV across 28+ UAE communities without residential proxy bills or DOM selector maintenance.

Every ready-sale row includes `vsDldSoldMedianPercent`, comparing asking `AED/sqft` against official 90-day DLD sold medians (`dldBenchmarkBasis`: `building` when `n >= 3`, falling back to `community`, or `null` when transaction volume is thin).

## Quickstart (Python)

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Set your Apify API token (`cp .env.example .env` for local reference, then export the variable):

```bash
export APIFY_TOKEN="apify_api_your_token_here"
```

On Windows PowerShell:

```powershell
$env:APIFY_TOKEN="apify_api_your_token_here"
```

3. Run the filter script to fetch ready listings priced at or below 90-day DLD sold medians (`vsDldSoldMedianPercent <= 0`) and export `bayut_under_dld.csv`:

```bash
python bayut_feed.py
```

### Sample Output (`sample_dubai_marina.csv`)

[`sample_dubai_marina.csv`](./sample_dubai_marina.csv) contains 15 unedited real records fetched from [`https://actors.zapstackguides.com/samples/bayut-sale.json`](https://actors.zapstackguides.com/samples/bayut-sale.json), filtered with the exact `bayut_feed.py` rule (`completionStatus == "ready"` and `vsDldSoldMedianPercent <= 0`). Personal/broker contact columns (`agent1Name`, `agent1Phone`, `agencyName`) are masked as `hidden` in the public sample CSV for privacy; live Apify runs return full fields under applicable data laws. Inspect it locally before spending any Apify credit.

## Ready-to-Run Public Tasks

Run these pre-configured public tasks directly in Apify Console or via the Apify Tasks API:

| Task Slug | Target Scope | Link |
| --- | --- | --- |
| `nightly-bulk-feed-dld-benchmark` | Up to 1,000 sale rows across Dubai Marina, JBR, Business Bay, JVC, and Dubai Hills Estate with DLD sold medians | [Open Task](https://apify.com/kotaro001/nightly-bulk-feed-dld-benchmark?fpr=kg5c4o) |
| `dubai-marina-jbr-below-community-median` | Ready sale listings in Dubai Marina & JBR priced `10%+` below community median/sqft | [Open Task](https://apify.com/kotaro001/dubai-marina-jbr-below-community-median?fpr=kg5c4o) |
| `abu-dhabi-reem-yas-saadiyat` | Abu Dhabi residential sales across Al Reem Island, Yas Island, and Saadiyat Island | [Open Task](https://apify.com/kotaro001/abu-dhabi-reem-yas-saadiyat?fpr=kg5c4o) |

## MCP Configuration (Claude Desktop / Cursor / ChatGPT)

Connect your AI coding client to Apify's hosted endpoint `https://mcp.apify.com?tools=actors,docs,storage,runs` (OAuth supported) or run `@apify/actors-mcp-server` locally over stdio and reference Actor ID `JEBBiiZaGp1EX33sA`:

```json
{
  "mcpServers": {
    "apify": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

## Key Output Fields (Subset of 91 Columns)

- **Identity & Pricing:** `externalID`, `title`, `propertyType`, `price`, `priceNumeric`, `pricePerSqftAed`, `areaSqft`, `bedrooms`, `bathrooms`
- **Location:** `emirate`, `community`, `towerOrBuilding`, `completionStatus`
- **DLD & Market Spreads:** `dldMedianSoldPriceAed`, `dldMedianSoldPricePerSqftAed`, `vsDldSoldMedianPercent`, `dldSampleTransactionsCount`, `dldBenchmarkBasis`, `belowCommunityMedianPercent`
- **Signals & Contacts:** `goldenVisaEligible`, `isVerified`, `isTruBroker`, `daysOnMarket`, `agent1Name`, `agent1Phone`, `agencyName`, `url` *(contact columns masked as `hidden` in public sample CSV)*

Full 91-column documentation, cURL/Node.js tabs, and pricing estimator: [https://propdealradar.com/developers/bayut-api](https://propdealradar.com/developers/bayut-api).
