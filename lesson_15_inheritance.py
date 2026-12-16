
# Lesson 15: Python Inheritance

# Parent Class
class Employee:

    def __init__(self, name, employee_id, department, salary):
        self.name = name
        self.employee_id = employee_id
        self.department = department
        self.salary = salary

    def display_details(self):
        print("\n--- Employee Details ---")
        print("Name:", self.name)
        print("Employee ID:", self.employee_id)
        print("Department:", self.department)
        print("Monthly Salary:", self.salary)


# Child Class 1
class QualityManager(Employee):

    def quality_audit(self):
        print("Responsibility: Quality Audit")
        print("ISO 9001:2015 Compliance")
        print("Customer Audit Management")


# Child Class 2
class ProductionOperator(Employee):

    def production_work(self):
        print("Responsibility: Production Operations")
        print("Copper Powder Manufacturing")
        print("Production Process Monitoring")


# Create Quality Manager Object
manager = QualityManager(
    "Rakesh Kumar",
    "EMP001",
    "Quality Assurance",
    75000
)

manager.display_details()
manager.quality_audit()


# Create Production Operator Object
operator = ProductionOperator(
    "Production Employee",
    "EMP002",
    "Production",
    25000
)

operator.display_details()
operator.production_work()


# Child Class 3
class maintenanceEngineer(Employee):

    def maintenance_work(self):
        print("Responsibility: Maintenance Operations")
        print("Equipment Maintenance")
        print("Preventive Maintenance Scheduling")


# Create Maintenance Engineer Object
engineer = maintenanceEngineer(
    "John Doe",
    "EMP003",
    "Maintenance",
    35000
)

engineer.display_details()
engineer.maintenance_work()
