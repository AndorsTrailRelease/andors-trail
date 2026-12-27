import json
from pathlib import Path
from collections import defaultdict

SOURCE_DIR = Path(
    r"C:\AT\AndorsTrailRelease\andors-trail\AndorsTrail\res\raw"
)

groups = defaultdict(lambda: defaultdict(list))
errors = 0

# Read all JSON files
for file in sorted(SOURCE_DIR.glob("*list*.json")):

    # Determine group from filename
    group = file.stem.split("list", 1)[0] + "list"

    try:
        with file.open(encoding="utf-8-sig") as f:
            data = json.load(f)
    except (OSError, ValueError) as e:
        print(f"ERROR: {file.name}: {e}")
        errors += 1
        continue

    if not isinstance(data, list):
        print(f"ERROR: Unexpected structure: {file.name}")
        errors += 1
        continue

    # Collect IDs of top-level objects
    for index, entry in enumerate(data, start=1):
        if isinstance(entry, dict) and "id" in entry:
            groups[group][entry["id"]].append(
                (file.name, index)
            )

# Check for duplicates
duplicates = 0

for group, ids in sorted(groups.items()):
    print(f"\n--- {group} ---")

    group_duplicates = 0

    for id_value, locations in sorted(ids.items()):
        if len(locations) > 1:
            print(f"  Duplicate ID: {id_value}")

            for filename, index in locations:
                print(f"    {filename} (entry {index})")

            group_duplicates += 1

    duplicates += group_duplicates

    print(f"  Unique IDs: {len(ids)}")
    print(f"  Duplicate IDs: {group_duplicates}")

# Summary
print("\n========== SUMMARY ==========")
print(f"Duplicate IDs: {duplicates}")
print(f"Read errors:   {errors}")

if duplicates == 0 and errors == 0:
    print("OK - No duplicate IDs found.")

raise SystemExit(1 if duplicates or errors else 0)