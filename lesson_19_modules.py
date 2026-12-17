# Lesson 19: Python Modules

# Example 1: Math Module

import math

production_quantity = 500

square_root = math.sqrt(production_quantity)

print("Production Quantity:", production_quantity)
print("Square Root:", square_root)
print("Value of Pi:", math.pi)

# Example 2: Random Module

import random

mesh_results = [92, 95, 88, 97, 90, 96]

sample_result = random.choice(mesh_results)

print("\nRandom Quality Sample:", sample_result)

if sample_result >= 90:
    print("Quality Status: PASS")
else:
    print("Quality Status: FAIL")

# Example 3: Date and Time Module

import datetime

today = datetime.date.today()

current_time = datetime.datetime.now()

print("\nInspection Date:", today)
print("Current Date and Time:", current_time)

# Example 4: Custom Module

import production

input_material = 500
production_quantity = 450

efficiency = production.calculate_efficiency(
    input_material,
    production_quantity
)

status = production.production_status(efficiency)

print("\n--- Production Report ---")
print("Input Material:", input_material, "KG")
print("Production Quantity:", production_quantity, "KG")
print("Production Efficiency:", efficiency, "%")
print("Production Status:", status)

# Example 5: Multiple Quality Tests

import quality

mesh_results = [85, 90, 92, 88, 96, 99]

print("\n--- Multiple Quality Inspection ---")

for mesh in mesh_results:

    status = quality.check_mesh_result(mesh)

    print("Mesh Result:", mesh, "%", "| Status:", status)

