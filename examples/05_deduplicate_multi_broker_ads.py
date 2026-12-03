"""Cluster competing broker ads for the same apartment layout to spot price spreads."""

import os
import sys
from collections import defaultdict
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
        "listingType": "buy",
        "communities": ["Dubai Marina", "JVC"],
        "completionStatus": "ready",
        "maxItems": 150,
    })
    items = client.dataset(run["defaultDatasetId"]).list_items().items

    clusters: dict[tuple, list[dict]] = defaultdict(list)
    for row in items:
        community = (row.get("community") or "Unknown").strip()
        tower = (row.get("towerOrBuilding") or "").strip().lower()
        area = row.get("areaSqft")
        price = row.get("priceNumeric")
        beds = row.get("bedrooms")
        if not tower or area is None or price is None or beds is None:
            continue
        sqft_band = round(float(area) / 15.0) * 15
        clusters[(community, tower, beds, sqft_band)].append(row)

    spreads = []
    for key, group in clusters.items():
        unique_ids = {r.get("externalID") for r in group if r.get("externalID")}
        if len(group) < 2 or len(unique_ids) < 2:
            continue
        prices = sorted(r["priceNumeric"] for r in group)
        spreads.append((prices[-1] - prices[0], key, len(group), prices[0], prices[-1]))

    spreads.sort(key=lambda item: item[0], reverse=True)
    print(f"Found {len(spreads)} multi-broker layout clusters across {len(items)} rows.")
    for diff, key, count, low, high in spreads[:5]:
        print(f"  {key[0]} | {key[1]} | {key[2]}BR ~{key[3]}sqft | {count} ads | AED {low:,} - {high:,} (spread {diff:,})")


if __name__ == "__main__":
    main()
