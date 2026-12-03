"""Compare ready Bayut asking prices against 90-day DLD sold medians (n >= 3)."""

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
OUTPUT_CSV = "bayut_dld_90d_spread.csv"
COLUMNS = [
    "externalID", "community", "towerOrBuilding", "bedrooms", "areaSqft",
    "priceNumeric", "pricePerSqftAed", "dldMedianSoldPriceAed",
    "dldMedianSoldPricePerSqftAed", "vsDldSoldMedianPercent",
    "dldSampleTransactionsCount", "dldBenchmarkBasis", "goldenVisaEligible", "url",
]


def main() -> None:
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        sys.exit("Missing APIFY_TOKEN environment variable.")

    client = ApifyClient(token)
    run = client.actor(ACTOR_ID).call(run_input={
        "listingType": "buy",
        "communities": ["Dubai Marina", "JVC", "Business Bay"],
        "completionStatus": "ready",
        "onlyVerified": True,
        "maxItems": 150,
    })
    items = client.dataset(run["defaultDatasetId"]).list_items().items
    benchmarked = [
        r for r in items
        if (r.get("dldSampleTransactionsCount") or 0) >= 3
        and r.get("vsDldSoldMedianPercent") is not None
    ]
    benchmarked.sort(key=lambda r: r["vsDldSoldMedianPercent"])

    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=COLUMNS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(benchmarked)
    print(f"Exported {len(benchmarked)} DLD-benchmarked rows (n >= 3) to {OUTPUT_CSV}.")


if __name__ == "__main__":
    main()
