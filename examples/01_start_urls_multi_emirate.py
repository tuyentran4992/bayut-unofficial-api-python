"""Pull multi-emirate listings via single-area Bayut startUrls (Dubai + Sharjah)."""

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

# Each source URL caps at 750 rows (30 pages x 25). For larger areas, slice by price_min/price_max:
#   "https://www.bayut.com/for-sale/property/dubai/dubai-marina/?price_max=1499999",
#   "https://www.bayut.com/for-sale/property/dubai/dubai-marina/?price_min=1500000&price_max=2499999",
START_URLS = [
    "https://www.bayut.com/for-sale/apartments/dubai/town-square/?completion_status=off-plan",
    "https://www.bayut.com/for-sale/apartments/sharjah/aljada/",
]


def main() -> None:
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        sys.exit("Missing APIFY_TOKEN environment variable.")

    client = ApifyClient(token)
    run = client.actor(ACTOR_ID).call(run_input={
        "startUrls": START_URLS,
        "maxItems": 40,
    })
    items = client.dataset(run["defaultDatasetId"]).list_items().items
    print(f"Fetched {len(items)} deduplicated listings across {len(START_URLS)} startUrls.")
    for row in items[:5]:
        print(
            row.get("emirate"),
            "|",
            row.get("community"),
            "|",
            row.get("completionStatus"),
            "|",
            row.get("price"),
            "|",
            row.get("url"),
        )


if __name__ == "__main__":
    main()
