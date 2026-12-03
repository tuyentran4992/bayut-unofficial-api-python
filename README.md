# Bayut API Python Starter (Unofficial Bayut Scraper + MCP + DLD Comps)

Python examples, MCP configurations, and REST snippets for querying live UAE property listings from Bayut in **91 flat columns** across all **7 UAE emirates** (`buy`, `rent`, `commercial-buy`, `commercial-rent`), joined with 90-day Dubai Land Department (DLD) sold medians on ready Dubai sales.

Runs on Apify Actor [`kotaro001/bayut-com-scraper`](https://apify.com/kotaro001/bayut-com-scraper?fpr=kg5c4o) (Actor ID: `JEBBiiZaGp1EX33sA`) via the [Bayut Scraper API](https://apify.com/kotaro001/bayut-com-scraper/api?fpr=kg5c4o) without residential proxy setup.

- **Bayut API Reference & Schema:** [propdealradar.com/developers/bayut-api](https://propdealradar.com/developers/bayut-api)
- **Sample Dataset:** [`sample_dubai_sale.csv`](./sample_dubai_sale.csv) (`15` masked UAE ready-sale records)
- **Pricing:** `$0.020` per 20-row default test (`$0.755/1K` Free/Starter, `$0.554/1K` Scale) + `$0.00` proxy fees. Apify's `$5/mo` Free credit covers up to `6,660` rows across multiple areas (`50-row` Free cap removed).
- **Status:** Automated daily QA verified (530/530 passing checks) · Active daily monitoring

---

## Quickstart (10 Seconds in Python or cURL)

### 1. Install & Set Token

```bash
pip install -r requirements.txt                 # macOS/Linux: pip3 install -r requirements.txt
cp .env.example .env                            # set APIFY_TOKEN inside .env
# Or export directly:
export APIFY_TOKEN="apify_api_your_token_here"  # PowerShell: $env:APIFY_TOKEN="apify_api_your_token_here"
```

### 2. Minimal Python Snippet

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("JEBBiiZaGp1EX33sA").call(run_input={
    "listingType": "buy",
    "communities": ["Dubai Marina", "/sharjah/al-nahda-sharjah"],
    "completionStatus": "ready",
    "maxItems": 20,
})
items = client.dataset(run["defaultDatasetId"]).list_items().items
for row in items[:5]:
    print(row.get("community"), row.get("price"), row.get("vsDldSoldMedianPercent"))
```

### 3. Direct cURL Call (JSON Response)

```bash
curl -X POST "https://api.apify.com/v2/acts/kotaro001~bayut-com-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"listingType":"buy","communities":["Dubai Marina","JBR"],"completionStatus":"ready","maxItems":20}'
```

---

## Runnable Python Scripts (`examples/` + Starter)

| Script | Workflow Covered | Key Input / Output Fields |
| --- | --- | --- |
| [`bayut_feed.py`](./bayut_feed.py) | Export ready sales at or below 90-day DLD sold medians to `bayut_under_dld.csv` | `completionStatus="ready"`, `vsDldSoldMedianPercent <= 0` |
| [`examples/01_start_urls_multi_emirate.py`](./examples/01_start_urls_multi_emirate.py) | Query multiple emirates via single-area Bayut `startUrls` (+ price-band slicing) | `startUrls`, `emirate`, `community`, `completionStatus` |
| [`examples/02_offplan_dubai_islands_dlrc.py`](./examples/02_offplan_dubai_islands_dlrc.py) | Export off-plan projects in Dubai Islands & DLRC with payment plans | `completionStatus="off_plan"`, `developerName`, `handoverDate`, `paymentPlanDownPercent` |
| [`examples/03_export_csv_dld_90d_spread.py`](./examples/03_export_csv_dld_90d_spread.py) | Join active Bayut asks against 90-day DLD sold medians (`n >= 3`) | `dldMedianSoldPricePerSqftAed`, `vsDldSoldMedianPercent`, `dldBenchmarkBasis` |
| [`examples/04_price_drops_only_price_changed.py`](./examples/04_price_drops_only_price_changed.py) | Track price-reduced stock across scheduled runs using `stateKey` | `onlyPriceChanged=True`, `stateKey`, `previousPrice`, `priceDiffPercent` |
| [`examples/05_deduplicate_multi_broker_ads.py`](./examples/05_deduplicate_multi_broker_ads.py) | Group competing broker ads on identical layouts to measure asking spreads | `towerOrBuilding`, `bedrooms`, `areaSqft`, `externalID`, `priceNumeric` |
| [`examples/06_commercial_office_retail_feed.py`](./examples/06_commercial_office_retail_feed.py) | Pull `commercial-rent` offices & retail while filtering out coworking desks | `listingType="commercial-rent"`, `isBusinessCentre`, `pricePerSqftAed` |

---

## Targeting All 7 UAE Emirates

Actor `JEBBiiZaGp1EX33sA` covers Dubai, Abu Dhabi, Sharjah, Ras Al Khaimah, Ajman, Umm Al Quwain, and Fujairah across four targeting modes:

1. **`communities` shortcuts & aliases:** `52` built-in shortcuts and `48` aliases (e.g., `"Dubai Marina"`, `"JVC"`, `"Al Reem Island"`, `"DLRC"`, `"Al Marjan Island"`).
2. **Exact names & `/<emirate>/...` slugs:** Pass exact Bayut names for live lookup, or paste path slugs stripped of `?query` (e.g., `"/sharjah/al-nahda-sharjah"`, `"/abu-dhabi/al-reef"`, `"/dubai/dubai-marina/marina-gate/marina-gate-1"`).
3. **Single-area `startUrls`:** Pass Bayut search URLs directly (overrides `communities` and `listingType`). Rejects `/uae/`, `?locations_ids=`, and `/property/details-*`.
4. **`locationIds`:** Pass numeric `externalID`s (`"5667"`), `"id:5178"`, or `/<emirate>/...` slugs (leading `/` required for whole emirates such as `"/dubai"`, `"/sharjah"`).

---

## MCP Configuration (Claude Desktop & Cursor)

Ready-to-copy configs live in [`mcp/`](./mcp/README.md):

- **Claude Desktop (`@apify/actors-mcp-server`):** [`mcp/claude_desktop_config.json`](./mcp/claude_desktop_config.json)
- **Cursor (`https://mcp.apify.com?tools=actors,docs,storage,runs`):** [`mcp/cursor_mcp.json`](./mcp/cursor_mcp.json)
- **Setup & Prompt Examples:** [`mcp/README.md`](./mcp/README.md)

---

## Real Output Preview (`sample_dubai_sale.csv`)

First three rows from [`sample_dubai_sale.csv`](./sample_dubai_sale.csv) (`15` ready-sale records where `vsDldSoldMedianPercent <= 0`):

| externalID | community | towerOrBuilding | price | pricePerSqftAed | dldMedianSoldPricePerSqftAed | vsDldSoldMedianPercent | dldSampleTransactionsCount | dldBenchmarkBasis | goldenVisaEligible | agent1Name | agent1Phone | agencyName |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- | --- | --- | --- |
| `16904645` | Mudon | Mudon Al Ranim 7 | `AED 3,199,999` | `1093.64` | `1755.73` | `-37.71` | `4` | `building` | `True` | `hidden` | `hidden` | `hidden` |
| `16862936` | Mudon | Mudon Al Ranim 6 | `AED 3,340,000` | `1142.66` | `1809.32` | `-36.85` | `23` | `building` | `True` | `hidden` | `hidden` | `hidden` |
| `17155415` | Mudon | Mudon Al Ranim 5 | `AED 3,600,000` | `1236.26` | `1931.58` | `-36.0` | `16` | `building` | `True` | `hidden` | `hidden` | `hidden` |

*Contact fields (`agent1Name`, `agent1Phone`, `agencyName`) are masked as `hidden` in [`sample_dubai_sale.csv`](./sample_dubai_sale.csv) for public privacy; live Apify runs return published brokerage contacts.*

---

## Pay-Per-Event Pricing Summary

| Plan Tier | Start Fee / Run | Per Listing | 20 Rows (Default) | 1,000 Rows Total | Included Monthly Credit |
| --- | ---: | ---: | ---: | ---: | --- |
| **Free / Starter (Bronze)** | `$0.005` | `$0.00075` | `$0.020` | `$0.755` | `$5/mo` Free (`6,660` rows) / `$19/mo` Starter |
| **Scale (Silver) / Business (Gold+)** | `$0.004` | `$0.00055` | `$0.015` | `$0.554` | `$199/mo` Scale / `$999/mo` Business |

All `91` flat columns and compute are included with `$0.00` separate proxy or detail-page charges.

---

## Data Limits & Null Rules

- **750 rows/source cap (`30 pages x 25`):** Each community, slug, or `startUrl` caps at `750` rows. Split larger communities into multiple `startUrls` by `?price_min=...&price_max=...`, `beds_in`, or `completion_status=ready` / `off-plan` (duplicates across slices are removed before export and billing).
- **Unrecognized plain names:** Return `0` rows (`$0.00` listing charge; start fee still applies) instead of substituting another area.
- **DLD 90-day benchmarks:** Ready Dubai sales only (`150–8,000 AED/sqft`, `dldSampleTransactionsCount >= 3` at `building` -> `community` level). Always `null` on rentals, off-plan rows, and the other 6 emirates.
- **Nullable payload fields:** `permitNumber` is `0/50` on Bayut search payloads and stays `null`. `agent1Whatsapp` is nulled out when a number repeats on `>= 80%` of an agency's batch. `furnishing="partly_furnished"` queries Bayut's `unfurnished` filter; when using `startUrls`, set `furnishing` explicitly in input JSON because default `"all"` overrides URL params.

---

## n8n Workflow Template (Daily Dubai Deal Alerts)

Run a deterministic 7-step n8n automation every morning at 8:00 AM using the official Apify community node (`@apify/n8n-nodes-apify`, tested on `v0.9.1`) with `$0` external proxy fees and `$0` LLM API costs:

- **Download Sanitized Workflow JSON:** [`n8n/bayut-dubai-price-spreads-dld-deals.workflow.json`](./n8n/bayut-dubai-price-spreads-dld-deals.workflow.json) (load in n8n via **Workflow -> Import from File**; credentials intentionally stripped)
- **Ready-to-Copy 2-Tab Google Sheet:** [Make a Copy (`Clean Deals` + `Price Spread Audit`)](https://docs.google.com/spreadsheets/d/1PUHU_mr998ZMrBocGuLvYLQ0pI1gxgNU4kerO1k8Xjg/copy)
- **What it does:** Pulls `150` live Dubai ready sales via [`kotaro001/bayut-com-scraper`](https://apify.com/kotaro001/bayut-com-scraper?fpr=kg5c4o), groups competing broker ads per apartment layout, tags `< -40%` square-foot anomalies as `Check Sqft Outlier`, updates both Google Sheet tabs in place (`Map Automatically`), and emails a 2-table Gmail digest (`Top 5 Under-DLD Ready Sales` + `Top 5 Multi-Agency Price Spreads`).
- **Run cost:** `$0.1175` per `150`-listing run (`~$3.53/month` for 30 daily runs on Free/Bronze, inside Apify's `$5.00/month` Free credit).

---

## Reference & Use-Case Guides

- [Bayut Scraper API](https://apify.com/kotaro001/bayut-com-scraper/api?fpr=kg5c4o) · [Apify Store Listing](https://apify.com/kotaro001/bayut-com-scraper?fpr=kg5c4o)
- [Bayut API Reference (91-Column Schema & Cost Estimator)](https://propdealradar.com/developers/bayut-api)
- [DLD sold price benchmarking guide](https://propdealradar.com/developers/bayut-api/use-case/dld-sold-price-benchmarking)
- [Dubai real estate database schema](https://propdealradar.com/developers/bayut-api/use-case/dubai-real-estate-database)
- [Dubai real estate CRM sync guide](https://propdealradar.com/developers/bayut-api/use-case/crm-broker-leads-sync)
- [Dubai real estate agents & brokers list](https://propdealradar.com/developers/bayut-api/use-case/dubai-real-estate-agents-brokers-list)
- [Dubai real estate market report & price graphs](https://propdealradar.com/developers/bayut-api/use-case/dubai-real-estate-market-report-statistics)
- [Dubai property management software data feed](https://propdealradar.com/developers/bayut-api/use-case/dubai-real-estate-software-data-feed)
- [Bayut scraper Python, n8n & CSV setup](https://propdealradar.com/developers/bayut-api/use-case/bayut-scraper-python-n8n-csv)

## License

MIT — see [LICENSE](./LICENSE).
