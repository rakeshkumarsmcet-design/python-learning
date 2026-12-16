
# Lesson 11: Python Strings and String Methods

# Example 1: Basic Strings

company = "Gopi Metal Powders LLP"
material = "Copper Powder"

print("--- Basic Information ---")
print("Company:", company)
print("Material:", material)


# Example 2: Uppercase and Lowercase

print("\nUppercase:", company.upper())
print("Lowercase:", company.lower())
print("Title Case:", material.title())


# Example 3: Remove Extra Spaces

batch_no = "  CP-001  "

print("\nOriginal:", batch_no)
print("Clean Batch Number:", batch_no.strip())


# Example 4: Replace Text

product = "Copper Powder"

new_product = product.replace("Copper", "Tin")

print("\nOriginal Product:", product)
print("New Product:", new_product)


# Example 5: Search in Strings

description = "Copper Powder 53 Micron"

print("\nContains Copper:", "Copper" in description)
print("Description Length:", len(description))


# Example 6: Split and Join

materials = "Copper,Tin,Iron,Nickel"

material_list = materials.split(",")

print("\nMaterial List:", material_list)

updated_materials = " | ".join(material_list)

print("Updated List:", updated_materials)


# Example 7: Practical Quality Inspection

batch = "CP-2026-001"
status = "PASS"
mesh_result = 96

print("\n--- Quality Report ---")
print("Batch Number:", batch)
print("Status:", status)
print("Mesh Result:", str(mesh_result) + "%")

if status == "PASS":
    print("Final Decision: Material Accepted")
else:
    print("Final Decision: Material Rejected")
