# Lesson 18: Python Abstraction

from abc import ABC, abstractmethod

class ManufacturingProcess(ABC):

    @abstractmethod
    def perform_process(self):
        pass


# Child Class 1

class QualityDepartment(ManufacturingProcess):

    def perform_process(self):
        print("Quality Department: Checking Copper Powder")
        print("Testing Mesh Size, Apparent Density and Flow Rate")


# Child Class 2

class ProductionDepartment(ManufacturingProcess):

    def perform_process(self):
        print("Production Department: Monitoring Production")
        print("Checking Water Pressure and Production Quantity")

# Child Class 3

class MaintenanceDepartment(ManufacturingProcess):

    def perform_process(self):
        print("Maintenance Department: Equipment Inspection")
        print("Checking Pumps, Motors and Bearings")

# Child Class 4

class DispatchDepartment(ManufacturingProcess):

    def perform_process(self):
        print("Dispatch Department: Preparing for Shipment")
        print("Checking Packaging, Labeling and Documentation")

# Create Objects

quality = QualityDepartment()
production = ProductionDepartment()
maintenance = MaintenanceDepartment()
dispatch = DispatchDepartment()

# Execute Manufacturing Processes

departments = [quality, production, maintenance, dispatch]

print("=== COPPER POWDER MANUFACTURING ===")

for department in departments:
    department.perform_process()
    print("-----------------------------")

print("=== PROCESS COMPLETED ===")