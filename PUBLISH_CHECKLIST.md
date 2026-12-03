# GitHub Update Checklist (Existing Repo)

Target existing public repository: `https://github.com/tuyentran4992/bayut-unofficial-api-python`
(**DO NOT** create a second repository; keep `n8n/bayut-dubai-price-spreads-dld-deals.workflow.json` V1 unchanged to match the live Medium article until n8n approves V2.)

## Step 1: Verify Locked Files & Local Checks Before Pushing

- Confirm `n8n/bayut-dubai-price-spreads-dld-deals.workflow.json`, `bayut_feed.py`, and `sample_dubai_sale.csv` have `0` changed lines.
- Verify `.env` is absent (`git status` should never list `.env`).
- Confirm all `6` scripts in `examples/` pass `python -m py_compile` and JSON files in `mcp/` parse cleanly.

## Step 2: Commit & Push to Existing `main`

Run inside your synced clone of `tuyentran4992/bayut-unofficial-api-python`:

```bash
git status
git add README.md PUBLISH_CHECKLIST.md examples/ mcp/
git commit -m "Add 6 Python API examples, MCP configs, and 7-emirate v0.1.72 docs"
git push origin main
```

## Step 3: Update About Description & GitHub Topics

On the repository homepage (`https://github.com/tuyentran4992/bayut-unofficial-api-python`), click the **About** gear icon and set:

- **Website:** `https://propdealradar.com/developers/bayut-api`
- **Description:** `Unofficial Bayut API & Python scraper across all 7 UAE emirates (91 flat columns, 90-day DLD sold medians, MCP & n8n).`
- **10 Recommended GitHub Topics:** `bayut`, `bayut-api`, `dubai-real-estate`, `uae-real-estate`, `proptech`, `apify`, `dld`, `python`, `mcp`, `real-estate-api`
