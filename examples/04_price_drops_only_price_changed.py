"""Track Bayut listings with recorded price drops using onlyPriceChanged + stateKey."""

import csv
import os
import sys
from pathlib import Path
from apify_client import ApifyClient

env_file = Path(__file__).resolve().parents[1] / ".env"
if env_file.is_file():
    for line in env_file.read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.lstrip().startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip("'\""))

ACTOR_ID = "JEBBiiZaGp1EX33sA"
OUTPUT_CSV = "bayut_price_drops.csv"
COLUMNS = [
    "externalID", "community", "towerOrBuilding", "previousPrice",
    "priceNumeric", "priceDiff", "priceDiffPercent", "priceChangesCount",
    "daysOnMarket", "url",
]


def main() -> None:
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        sys.exit("Missing APIFY_TOKEN environment variable.")

    client = ApifyClient(token)
    run = client.actor(ACTOR_ID).call(run_input={
        "listingType": "buy",
        "communities": ["Dubai Marina", "Business Bay"],
        "onlyPriceChanged": True,
        "stateKey": "dubai-marina-price-drops",
        "maxItems": 100,
    })
    items = client.dataset(run["defaultDatasetId"]).list_items().items
    drops = sorted(items, key=lambda r: r.get("priceDiffPercent") or 0)

    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=COLUMNS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(drops)
    print(f"Saved {len(drops)} price-reduced listings to {OUTPUT_CSV}.")


if __name__ == "__main__":
    main()
