
# Lesson 12: Python File Handling

# Example 1: Write data into a file

file = open("production_report.txt", "w")

file.write("COPPER POWDER PRODUCTION REPORT\n")
file.write("Batch Number: CP-2026-001\n")
file.write("Production Quantity: 500 KG\n")
file.write("Mesh Result: 96%\n")
file.write("Quality Status: PASS\n")

file.close()

print("Production report created successfully!")


# Example 2: Read data from a file

file = open("production_report.txt", "r")

data = file.read()

print("\n--- Production Report ---")
print(data)

file.close()


# Example 3: Append new data to an existing file

file = open("production_report.txt", "a")

file.write("New Batch Number: CP-2026-002\n")
file.write("Production Quantity: 450 KG\n")

file.close()

print("New batch data added successfully!")


# Example 4: Read updated report using with

with open("production_report.txt", "r") as file:
    updated_data = file.read()

print("\n--- Updated Production Report ---")
print(updated_data)
