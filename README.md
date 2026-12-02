# Bayut Unofficial API & Scraper (Python + MCP)

Pull live UAE property listings from Bayut in **91 standardized flat columns**, joined with registered 90-day Dubai Land Department (DLD) sold medians, Golden Visa flags, and agent contact fields. Runs on Apify so you can query JSON or CSV from Python, cURL, or an MCP client without buying residential proxies.

- **Actor:** [kotaro001/bayut-com-scraper](https://apify.com/kotaro001/bayut-com-scraper?fpr=kg5c4o) (Actor ID: `JEBBiiZaGp1EX33sA`)
- **Developer Docs & 91-Column Schema:** [propdealradar.com/developers/bayut-api](https://propdealradar.com/developers/bayut-api)
- **Sample CSV Dataset:** [`sample_dubai_sale.csv`](./sample_dubai_sale.csv) (`15` masked UAE ready-sale records)
- **Pricing:** `$0.55–$0.75/1K` listings (`$0.755/1K` on Free/Starter, `$0.554/1K` on Scale) + `$0` proxy fees. Apify's `$5/mo` Free credit covers up to `6,660` listings (50-row Free cap removed).
- **Status:** Automated daily QA verified (530/530 passing checks) · Active daily monitoring

## Why Data & AI Teams Use This Over Custom Scrapers

Building a Bayut pipeline from scratch runs into three immediate walls:

1. **Bayut locks its official XML feed:** Official XML feeds are restricted to licensed UAE brokerages pushing their own inventory. External PropTech apps, underwriting tools, and AI agents get no read-only API access.
2. **Self-hosted scrapers burn proxies and break:** Running your own parser typically costs `$40–$100+/month` in residential proxies plus ongoing engineering hours whenever front-end selectors shift.
3. **Stacked actor billing and raw DLD gaps:** Multi-tier actors that layer compute, proxy, and detail-page charges exhaust a `$19/month` Starter plan in a few test runs, while raw DLD transaction exports lack live asking prices, matched building names, and active broker numbers.

[`kotaro001/bayut-com-scraper`](https://apify.com/kotaro001/bayut-com-scraper?fpr=kg5c4o) returns flat JSON or CSV across `28+` UAE communities (`buy`, `rent`, `commercial-buy`, and `commercial-rent`) from one API call. Every ready-sale row computes `vsDldSoldMedianPercent` by comparing asking `AED/sqft` against 90-day DLD sold medians (`dldBenchmarkBasis`: `building` when `n >= 3`, falling back to `community`, or `null` when transaction volume is thin).

## Real Output Preview (`sample_dubai_sale.csv`)

Inspect the first three real records from [`sample_dubai_sale.csv`](./sample_dubai_sale.csv) before running a single query (`15` total Dubai ready-sale records filtered with `completionStatus == "ready"` and `vsDldSoldMedianPercent <= 0`):

| externalID | community | towerOrBuilding | price | pricePerSqftAed | dldMedianSoldPricePerSqftAed | vsDldSoldMedianPercent | dldSampleTransactionsCount | dldBenchmarkBasis | goldenVisaEligible | agent1Name | agent1Phone | agencyName |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- | --- | --- | --- |
| `16904645` | Mudon | Mudon Al Ranim 7 | `AED 3,199,999` | `1093.64` | `1755.73` | `-37.71` | `4` | `building` | `True` | `hidden` | `hidden` | `hidden` |
| `16862936` | Mudon | Mudon Al Ranim 6 | `AED 3,340,000` | `1142.66` | `1809.32` | `-36.85` | `23` | `building` | `True` | `hidden` | `hidden` | `hidden` |
| `17155415` | Mudon | Mudon Al Ranim 5 | `AED 3,600,000` | `1236.26` | `1931.58` | `-36.0` | `16` | `building` | `True` | `hidden` | `hidden` | `hidden` |

*Note: Contact columns (`agent1Name`, `agent1Phone`, `agencyName`) are masked as `hidden` in [`sample_dubai_sale.csv`](./sample_dubai_sale.csv) for public privacy. Live Apify runs return populated contact fields for applicable records under data protection laws.*

## Quickstart (Python & cURL)

### Option A: Minimal Python Snippet (12 Lines)

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("JEBBiiZaGp1EX33sA").call(run_input={
    "listingType": "buy",
    "communities": ["Dubai Marina", "JBR"],
    "completionStatus": "ready",
    "maxItems": 100,
})
items = client.dataset(run["defaultDatasetId"]).list_items().items
deals = [
    r for r in items
    if r.get("vsDldSoldMedianPercent") is not None and r["vsDldSoldMedianPercent"] <= 0
]
print(f"Found {len(deals)} ready deals at or below 90-day DLD sold medians.")
```

### Option B: Direct cURL Call (JSON Response)

```bash
curl -X POST "https://api.apify.com/v2/acts/kotaro001~bayut-com-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"listingType":"buy","communities":["Dubai Marina","JBR"],"completionStatus":"ready","maxItems":20}'
```

### Option C: Run the Full Starter Script (`bayut_under_dld.csv`)

1. Install the Apify client and configure your token (`bayut_feed.py` auto-loads `.env`, or reads `APIFY_TOKEN` from your shell):

```bash
pip install -r requirements.txt                 # macOS/Linux: pip3 install -r requirements.txt
cp .env.example .env                            # then set APIFY_TOKEN inside .env
# Or export directly:
export APIFY_TOKEN="apify_api_your_token_here"  # PowerShell: $env:APIFY_TOKEN="apify_api_your_token_here"
```

2. Run [`bayut_feed.py`](./bayut_feed.py) to fetch ready sale listings, sort ascending by `vsDldSoldMedianPercent <= 0`, and export `bayut_under_dld.csv`:

```bash
python bayut_feed.py                            # macOS/Linux: python3 bayut_feed.py
```

Validate the full pipeline on an Apify Free account: the `$5/mo` Free credit covers up to `6,660` listings with the 50-row Free cap removed and no credit card required.

## Pricing Breakdown (Pay-Per-Event)

All `91` flat columns and cloud compute are included in one flat per-listing rate, with `$0` separate proxy or detail-page fees:

| Plan Tier | Start Fee / Run | Per Listing | 1,000 Listings Total | Included Monthly Credit |
| --- | ---: | ---: | ---: | --- |
| **Free / Starter (Bronze)** | `$0.005` | `$0.00075` | `$0.755` | `$5/mo` Free (up to `6,660` rows) / `$19/mo` Starter |
| **Scale (Silver) / Business (Gold+)** | `$0.004` | `$0.00055` | `$0.554` | `$199/mo` Scale / `$999/mo` Business |

## Ready-to-Run Public Tasks

Launch these pre-configured public tasks in Apify Console or trigger them via the Apify Tasks API without writing input JSON:

| Task Slug | Target Scope | Link |
| --- | --- | --- |
| `nightly-bulk-feed-dld-benchmark` | Up to `1,000` sale rows across Dubai Marina, JBR, Business Bay, JVC, and Dubai Hills Estate with DLD sold medians | [Open Task](https://apify.com/kotaro001/nightly-bulk-feed-dld-benchmark?fpr=kg5c4o) |
| `dubai-marina-jbr-below-community-median` | Ready sale listings in Dubai Marina & JBR priced `10%+` below community median/sqft | [Open Task](https://apify.com/kotaro001/dubai-marina-jbr-below-community-median?fpr=kg5c4o) |
| `abu-dhabi-reem-yas-saadiyat` | Abu Dhabi residential sales across Al Reem Island, Yas Island, and Saadiyat Island | [Open Task](https://apify.com/kotaro001/abu-dhabi-reem-yas-saadiyat?fpr=kg5c4o) |

## MCP Configuration (Claude Desktop / Cursor / ChatGPT)

Connect an AI agent or IDE directly to Apify's hosted MCP server at `https://mcp.apify.com?tools=actors,docs,storage,runs` (OAuth supported), or run `@apify/actors-mcp-server` locally over stdio and reference Actor ID `JEBBiiZaGp1EX33sA`:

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

## n8n Workflow Template (Daily Dubai Deal Alerts)

Run a deterministic 7-step n8n automation every morning at 8:00 AM using the official Apify community node (`@apify/n8n-nodes-apify`, tested on `v0.9.1`) with `$0` external proxy fees and `$0` LLM API costs:

- **Download Sanitized Workflow JSON:** [`n8n/bayut-dubai-price-spreads-dld-deals.workflow.json`](./n8n/bayut-dubai-price-spreads-dld-deals.workflow.json) (load in n8n via **Workflow -> Import from File**; credentials intentionally stripped)
- **Ready-to-Copy 2-Tab Google Sheet:** [Make a Copy (`Clean Deals` + `Price Spread Audit`)](https://docs.google.com/spreadsheets/d/1PUHU_mr998ZMrBocGuLvYLQ0pI1gxgNU4kerO1k8Xjg/copy)
- **What it does:** Pulls `150` live Dubai ready sales via [`kotaro001/bayut-com-scraper`](https://apify.com/kotaro001/bayut-com-scraper?fpr=kg5c4o), groups competing broker ads per apartment layout, tags `< -40%` square-foot anomalies as `Check Sqft Outlier`, updates both Google Sheet tabs in place (`Map Automatically`), and emails a 2-table Gmail digest (`Top 5 Under-DLD Ready Sales` + `Top 5 Multi-Agency Price Spreads`).
- **Run cost:** `$0.1175` per `150`-listing run (`~$3.53/month` for 30 daily runs on Free/Bronze, inside Apify's `$5.00/month` Free credit).

## Key Output Fields (Subset of 91 Columns)

- **Identity & Pricing:** `externalID`, `title`, `propertyType`, `price`, `priceNumeric`, `pricePerSqftAed`, `areaSqft`, `bedrooms`, `bathrooms`
- **Location & Status:** `emirate`, `community`, `towerOrBuilding`, `completionStatus`
- **DLD & Market Spreads:** `dldMedianSoldPriceAed`, `dldMedianSoldPricePerSqftAed`, `vsDldSoldMedianPercent`, `dldSampleTransactionsCount`, `dldBenchmarkBasis`, `belowCommunityMedianPercent`
- **Signals & Contacts:** `goldenVisaEligible`, `isVerified`, `isTruBroker`, `daysOnMarket`, `agent1Name`, `agent1Phone`, `agencyName`, `url` *(contact fields masked as `hidden` in [`sample_dubai_sale.csv`](./sample_dubai_sale.csv))*

Full 91-column field dictionary, Node.js snippets, and pricing calculator: [https://propdealradar.com/developers/bayut-api](https://propdealradar.com/developers/bayut-api).

## License

MIT — see [LICENSE](./LICENSE).
