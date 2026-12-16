
# Lesson 10: Python Tuples and Sets

# Example 1: Python Tuple

production_targets = (90, 95, 100, 105, 110)

print("--- Production Targets ---")
print(production_targets)

print("First Target:", production_targets[0])
print("Total Targets:", len(production_targets))
print("Maximum Target:", max(production_targets))


# Example 2: Python Set

mesh_results = {92, 95, 88, 96, 92, 95}

print("\n--- Unique Mesh Results ---")
print(mesh_results)

print("Total Unique Results:", len(mesh_results))


# Example 3: Add and Remove Items

mesh_results.add(98)
mesh_results.discard(88)

print("\nUpdated Mesh Results:", mesh_results)


# Example 4: Set Operations

batch_A = {92, 95, 88, 96}
batch_B = {95, 96, 98, 100}

print("\nCommon Results:", batch_A.intersection(batch_B))
print("All Results:", batch_A.union(batch_B))
print("Only Batch A:", batch_A.difference(batch_B))


# Example 5: Quality Inspection

quality_results = (92, 95, 85, 96, 88, 98)

passed = 0
failed = 0

for result in quality_results:
    if result >= 90:
        passed += 1
    else:
        failed += 1

print("\n--- Quality Summary ---")
print("Total Batches:", len(quality_results))
print("Passed Batches:", passed)
print("Failed Batches:", failed)
