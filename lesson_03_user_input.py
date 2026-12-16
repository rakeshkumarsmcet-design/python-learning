
# Lesson 03: Python User Input

# Take user information
name = input("Enter your name: ")
age = int(input("Enter your age: "))
salary = float(input("Enter your monthly salary: "))

# Display information
print("\n--- Employee Information ---")
print("Name:", name)
print("Age:", age)
print("Monthly Salary:", salary)

# Calculate annual salary
annual_salary = salary * 12

print("Annual Salary:", annual_salary)
increase_percentage = float(input("Enter the percentage increase in salary:"))
# Calculate new salary after increase
new_salary = salary + (salary * (increase_percentage / 100))
print("New Monthly Salary after increase:", new_salary)
# Calculate new annual salary after increase
new_annual_salary = new_salary * 12
print("New Annual Salary after increase:", new_annual_salary)
