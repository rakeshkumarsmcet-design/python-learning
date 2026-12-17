
# Lesson 16: Python Polymorphism

# Class 1: Quality Manager
class QualityManager:

    def perform_task(self):
        print("Quality Manager: Inspecting Copper Powder Quality")
        print("Checking Mesh Result, AD and Flow Rate")


# Class 2: Production Operator
class ProductionOperator:

    def perform_task(self):
        print("Production Operator: Monitoring Production")
        print("Checking Water Pressure and Production Quantity")


# Class 3: Maintenance Engineer
class MaintenanceEngineer:

    def perform_task(self):
        print("Maintenance Engineer: Performing Equipment Maintenance")
        print("Checking Pump, Motor and Bearings")


# Create Objects
employee1 = QualityManager()
employee2 = ProductionOperator()
employee3 = MaintenanceEngineer()


# Polymorphism: Same method, different behaviour
employees = [employee1, employee2, employee3]

print("=== COPPER POWDER MANUFACTURING ===")

for employee in employees:
    employee.perform_task()
    print("------------------------------")
print("=== END OF TASKS ===")
