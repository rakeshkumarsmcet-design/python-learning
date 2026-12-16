
# Lesson 09: Python Functions

# Example 1: Simple Function

def greet():
    print("Welcome to Python Programming!")

greet()


# Example 2: Function with Parameters

def employee_details(name, department):
    print("\nEmployee Name:", name)
    print("Department:", department)

employee_details("Rakesh Kumar", "Quality Assurance")


# Example 3: Calculate Annual Salary

def calculate_annual_salary(monthly_salary):
    annual_salary = monthly_salary * 12
    return annual_salary

salary = 75000
annual = calculate_annual_salary(salary)

print("\nMonthly Salary:", salary)
print("Annual Salary:", annual)


# Example 4: Copper Powder Quality Inspection

def quality_inspection(batch_no, mesh_result):
    print("\nBatch Number:", batch_no)
    print("Mesh Result:", mesh_result, "%")

    if mesh_result >= 90:
        print("Quality Status: PASS")
    else:
        print("Quality Status: FAIL")


quality_inspection("CP-001", 96)
quality_inspection("CP-002", 85)


# Example 5: Calculate Average Production

def average_production(batches):
    total = sum(batches)
    average = total / len(batches)
    return average

production = [100, 120, 95, 150, 110]

print("\nAverage Production:", average_production(production))
