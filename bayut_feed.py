"""Fetch ready UAE Bayut listings priced at or below 90-day DLD sold medians."""

import csv
import os
import sys
from pathlib import Path
from apify_client import ApifyClient

env_file = Path(__file__).resolve().with_name(".env")
if env_file.is_file():
    for line in env_file.read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.lstrip().startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip("'\""))

ACTOR_ID = "JEBBiiZaGp1EX33sA"  # kotaro001/bayut-com-scraper
OUTPUT_CSV = "bayut_under_dld.csv"
COLUMNS = [
    "externalID", "title", "propertyType", "emirate", "community", "towerOrBuilding",
    "bedrooms", "bathrooms", "areaSqft", "price", "priceNumeric", "pricePerSqftAed",
    "completionStatus", "dldMedianSoldPriceAed", "dldMedianSoldPricePerSqftAed",
    "vsDldSoldMedianPercent", "dldSampleTransactionsCount", "dldBenchmarkBasis",
    "belowCommunityMedianPercent", "goldenVisaEligible", "isVerified", "isTruBroker",
    "daysOnMarket", "agent1Name", "agent1Phone", "agencyName", "url",
]


def main() -> None:
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        sys.exit("Missing APIFY_TOKEN environment variable.")

    client = ApifyClient(token)
    run = client.actor(ACTOR_ID).call(run_input={
        "listingType": "buy",
        "communities": ["Dubai Marina", "JBR"],
        "completionStatus": "ready",
        "maxItems": 100,
    })
    items = client.dataset(run["defaultDatasetId"]).list_items().items
    deals = [
        row for row in items
        if row.get("completionStatus") == "ready"
        and row.get("vsDldSoldMedianPercent") is not None
        and row["vsDldSoldMedianPercent"] <= 0
    ]
    deals.sort(key=lambda r: r["vsDldSoldMedianPercent"])

    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=COLUMNS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(deals)
    print(f"Saved {len(deals)} ready listings (<= DLD sold median) to {OUTPUT_CSV}.")


if __name__ == "__main__":
    main()
