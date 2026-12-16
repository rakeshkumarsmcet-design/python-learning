
# Lesson 08: Python Dictionaries

# Example 1: Employee Information Dictionary

employee = {
    "name": "Rakesh Kumar",
    "age": 27,
    "department": "Quality Assurance",
    "salary": 75000,
    "experience": 7
}

print("--- Employee Information ---")
print("Name:", employee["name"])
print("Age:", employee["age"])
print("Department:", employee["department"])
print("Salary:", employee["salary"])
print("Experience:", employee["experience"], "years")


# Example 2: Add New Information

employee["company"] = "Gopi Metal Powders LLP"
employee["location"] = "Jaipur"

print("\nUpdated Employee Information:")
print(employee)


# Example 3: Update Information

employee["salary"] = 80000

print("\nUpdated Salary:", employee["salary"])


# Example 4: Delete Information

del employee["age"]

print("\nAfter Deleting Age:")
print(employee)


# Example 5: Manufacturing Production Data

batch = {
    "batch_no": "CP-001",
    "material": "Copper Powder",
    "pressure": 180,
    "temperature": 1400,
    "mesh_result": 96,
    "status": "PASS"
}

print("\n--- Production Batch Details ---")

for key, value in batch.items():
    print(key, ":", value)


# Example 6: Quality Inspection

if batch["mesh_result"] >= 90:
    batch["inspection_result"] = "ACCEPTED"
else:
    batch["inspection_result"] = "REJECTED"

print("\nFinal Quality Result:", batch["inspection_result"])
