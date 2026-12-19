
# Lesson 22: Python JSON and API Handling

import json

# Example 1: Production Batch Data

batch = {
    "batch_number": "CP-2026-001",
    "water_pressure": 180,
    "mesh_result": 92,
    "production_quantity": 480,
    "quality_status": "PASS"
}

# Convert Python dictionary into JSON
json_data = json.dumps(batch, indent=4)

print("=== JSON PRODUCTION REPORT ===")
print(json_data)

# Convert JSON into Python dictionary
python_data = json.loads(json_data)

print("\n=== ACCESSING JSON DATA ===")
print("Batch Number:", python_data["batch_number"])
print("Water Pressure:", python_data["water_pressure"])
print("Mesh Result:", python_data["mesh_result"])
print("Quality Status:", python_data["quality_status"])


# Example 2: Save JSON File

with open("batch_report.json", "w") as file:
    json.dump(batch, file, indent=4)

print("\nJSON File Created Successfully")


# Example 3: Read JSON File

with open("batch_report.json", "r") as file:
    report = json.load(file)

print("\n=== BATCH REPORT FROM FILE ===")
print("Batch:", report["batch_number"])
print("Quantity:", report["production_quantity"], "KG")
print("Quality:", report["quality_status"])


# Example 4: Update JSON Data

print("\n=== UPDATE PRODUCTION BATCH ===")

batch["water_pressure"] = 185
batch["mesh_result"] = 95
batch["quality_status"] = "PASS"

print("Updated Water Pressure:", batch["water_pressure"])
print("Updated Mesh Result:", batch["mesh_result"])
print("Updated Quality Status:", batch["quality_status"])

# Save updated data
with open("batch_report.json", "w") as file:
    json.dump(batch, file, indent=4)

print("Updated JSON Report Saved Successfully")


# Example 5: JSON Quality Inspection

def quality_inspection(batch_data):

    if batch_data["mesh_result"] >= 90:
        status = "PASS"
    else:
        status = "FAIL"

    print("\n=== QUALITY INSPECTION ===")
    print("Batch:", batch_data["batch_number"])
    print("Mesh Result:", batch_data["mesh_result"], "%")
    print("Final Quality:", status)


quality_inspection(batch)

