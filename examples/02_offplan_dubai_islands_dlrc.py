"""Export off-plan apartment projects in Dubai Islands and DLRC with payment plans."""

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
OUTPUT_CSV = "offplan_dubai_islands_dlrc.csv"
COLUMNS = [
    "externalID", "community", "projectName", "developerName", "bedrooms", "areaSqft",
    "priceNumeric", "pricePerSqftAed", "completionPercentage", "handoverDate",
    "paymentPlanDownPercent", "paymentPlanPostHandoverPercent", "paymentPlanSummary", "url",
]


def main() -> None:
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        sys.exit("Missing APIFY_TOKEN environment variable.")

    client = ApifyClient(token)
    run = client.actor(ACTOR_ID).call(run_input={
        "listingType": "buy",
        "communities": ["Dubai Islands", "DLRC"],
        "completionStatus": "off_plan",
        "propertyTypes": ["apartment"],
        "maxItems": 60,
    })
    items = client.dataset(run["defaultDatasetId"]).list_items().items
    rows = [r for r in items if r.get("completionStatus") == "off_plan"]
    rows.sort(key=lambda r: (r.get("community") or "", r.get("pricePerSqftAed") or 999999))

    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=COLUMNS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {len(rows)} off-plan apartments to {OUTPUT_CSV}.")


if __name__ == "__main__":
    main()
