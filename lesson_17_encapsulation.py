
# Lesson 17: Python Encapsulation

class CopperBatch:

    def __init__(self, batch_number, pressure, mesh_result):

        # Public variable
        self.batch_number = batch_number

        # Protected variable (convention)
        self._pressure = pressure

        # Private variable (name mangling)
        self.__mesh_result = mesh_result

    # Getter method
    def get_mesh_result(self):
        return self.__mesh_result

    # Setter method
    def set_mesh_result(self, new_result):

        if 0 <= new_result <= 100:
            self.__mesh_result = new_result
            print("Mesh Result Updated Successfully")
        else:
            print("ERROR: Invalid Mesh Result")

    # Display batch details
    def display_details(self):

        print("\n--- COPPER POWDER BATCH REPORT ---")
        print("Batch Number:", self.batch_number)
        print("Water Pressure:", self._pressure, "bar")
        print("Mesh Result:", self.__mesh_result, "%")


# Create Object
batch1 = CopperBatch("CP-2026-001", 180, 96)

# Display original details
batch1.display_details()

# Access private data using getter
print("\nOriginal Mesh Result:", batch1.get_mesh_result())

# Update private data using setter
batch1.set_mesh_result(98)

# Display updated details
batch1.display_details()

# Try invalid value
batch1.set_mesh_result(150)
print("Updated Mesh Result:", batch1.get_mesh_result())
print("=== END OF BATCH REPORT ===")
