
# Lesson 06: Python Loops

# Example 1: For Loop
print("--- For Loop ---")

for i in range(1, 6):
    print("Production Batch:", i)


# Example 2: While Loop
print("\n--- While Loop ---")

count = 1

while count <= 5:
    print("Quality Inspection:", count)
    count += 1


# Example 3: Manufacturing Quality Check
print("\n--- Copper Powder Quality Check ---")

batches = [92, 95, 88, 96, 85]

for batch_no, mesh_result in enumerate(batches, start=1):

    print("Batch:", batch_no)
    print("-300 Mesh:", mesh_result, "%")

    if mesh_result >= 90:
        print("Result: PASS")
    else:
        print("Result: FAIL")

    print("----------------")
