import json
import csv
import os

INPUT_PATH = "data/raw_json/compliance_dataset.json"
OUTPUT_PATH = "data/processed/flattened_dataset.csv"

# Ensure processed folder exists
os.makedirs("data/processed", exist_ok=True)

with open(INPUT_PATH, "r") as f:
    data = json.load(f)

rows = []

for transaction in data:
    payload = transaction["payload"]
    labels = transaction["labels"]

    for field_name, value in payload.items():
        label = labels.get(field_name)
        rows.append([field_name, value, label])

with open(OUTPUT_PATH, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["field_name", "field_value", "label"])
    writer.writerows(rows)

print("Flattened dataset created successfully!")
print(f"Saved at: {OUTPUT_PATH}")
print(f"Total samples: {len(rows)}")