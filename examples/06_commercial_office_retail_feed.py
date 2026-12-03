"""Fetch commercial-rent offices & retail while isolating coworking business centres."""

import os
import statistics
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


def main() -> None:
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        sys.exit("Missing APIFY_TOKEN environment variable.")

    client = ApifyClient(token)
    run = client.actor(ACTOR_ID).call(run_input={
        "listingType": "commercial-rent",
        "communities": ["Business Bay", "JLT"],
        "propertyTypes": ["office", "retail"],
        "maxItems": 100,
    })
    items = client.dataset(run["defaultDatasetId"]).list_items().items

    business_centres = [r for r in items if r.get("isBusinessCentre") is True]
    standard = [r for r in items if r.get("isBusinessCentre") is not True]
    sqft_rates = [r["pricePerSqftAed"] for r in standard if r.get("pricePerSqftAed")]

    median_rate = round(statistics.median(sqft_rates), 2) if sqft_rates else None
    print(f"Total rows: {len(items)} | Standard offices/retail: {len(standard)} | Business centres excluded: {len(business_centres)}")
    print(f"Median annual rent per sqft (excluding business centres): {median_rate} AED/sqft")


if __name__ == "__main__":
    main()
