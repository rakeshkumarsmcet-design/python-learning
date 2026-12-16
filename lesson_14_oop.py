
# Lesson 14: Python Object-Oriented Programming (OOP)

# Create a ProductionBatch class

class ProductionBatch:

    # Constructor
    def __init__(self, batch_number, pressure, mesh_result, quantity):
        self.batch_number = batch_number
        self.pressure = pressure
        self.mesh_result = mesh_result
        self.quantity = quantity

    # Display batch information
    def display_batch(self):
        print("\n--- Production Batch Report ---")
        print("Batch Number:", self.batch_number)
        print("Water Pressure:", self.pressure, "bar")
        print("Mesh Result:", self.mesh_result, "%")
        print("Production Quantity:", self.quantity, "KG")

    # Quality inspection
    def quality_inspection(self):
        if self.mesh_result >= 90 and 160 <= self.pressure <= 185:
            print("Quality Status: PASS")
        else:
            print("Quality Status: FAIL")

    # Calculate production efficiency
    def production_efficiency(self, input_material):
        if input_material <= 0:
            print("Error: Input material must be greater than zero.")
            return

        efficiency = (self.quantity / input_material) * 100

        print("Production Efficiency:", round(efficiency, 2), "%")


# Create first batch object
batch1 = ProductionBatch("CP-001", 180, 96, 450)

# Display report
batch1.display_batch()

# Perform inspection
batch1.quality_inspection()

# Calculate efficiency
batch1.production_efficiency(500)


# Create second batch object
batch2 = ProductionBatch("CP-002", 170, 85, 400)

batch2.display_batch()
batch2.quality_inspection()
batch2.production_efficiency(500)

# Create third batch object
batch3 = ProductionBatch("CP-003", 180, 92, 480)

batch3.display_batch()
batch3.quality_inspection()
batch3.production_efficiency(500)
