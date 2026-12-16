
# Lesson 07: Python Lists

# Store production batch data
batches = [100, 120, 95, 150, 110]

print("--- Production Batch Data ---")

# Display all batches
for batch in batches:
    print("Production Quantity:", batch)

# Calculate total production
total = sum(batches)

# Calculate average production
average = total / len(batches)

print("\nTotal Production:", total)
print("Average Production:", average)

# Find highest and lowest production
print("Highest Production:", max(batches))
print("Lowest Production:", min(batches))

# Add a new batch
batches.append(130)

print("\nUpdated Batch List:", batches)

# Quality inspection results
mesh_results = [92, 95, 88, 96, 85]

passed = 0
failed = 0

for result in mesh_results:
    if result >= 90:
        passed += 1
    else:
        failed += 1

print("\n--- Quality Inspection Summary ---")
print("Total Batches:", len(mesh_results))
print("Passed Batches:", passed)
print("Failed Batches:", failed)
