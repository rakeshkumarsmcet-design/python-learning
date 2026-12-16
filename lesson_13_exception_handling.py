
# Lesson 13: Python Exception Handling

print("=== COPPER POWDER QUALITY INSPECTION ===")

try:
    # Take batch information
    batch_number = input("Enter Batch Number: ")

    pressure = float(input("Enter Water Pressure (bar): "))

    mesh_result = float(input("Enter -300 Mesh Result (%): "))

    production_qty = float(input("Enter Production Quantity (KG): "))

    # Validate production data
    print("\n--- Inspection Report ---")
    print("Batch Number:", batch_number)
    print("Water Pressure:", pressure, "bar")
    print("Mesh Result:", mesh_result, "%")
    print("Production Quantity:", production_qty, "KG")

    # Pressure validation
    if pressure < 160 or pressure > 185:
        print("Pressure Status: OUT OF RANGE")
    else:
        print("Pressure Status: ACCEPTED")

    # Mesh validation
    if mesh_result >= 90:
        print("Quality Status: PASS")
    else:
        print("Quality Status: FAIL")

    # Calculate production efficiency
    total_input = float(input("Enter Total Input Material (KG): "))

    efficiency = (production_qty / total_input) * 100

    print("Production Efficiency:", round(efficiency, 2), "%")

except ValueError:
    print("ERROR: Please enter valid numerical values.")

except ZeroDivisionError:
    print("ERROR: Total input material cannot be zero.")

except Exception as e:
    print("Unexpected Error:", e)

finally:
    print("\nInspection Process Completed.")
