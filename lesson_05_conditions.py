
# Lesson 05: Python Conditional Statements

# Employee Information
name = input("Enter employee name: ")
salary = float(input("Enter monthly salary: "))
experience = int(input("Enter experience in years: "))

print("\n--- Employee Assessment ---")
print("Name:", name)
print("Monthly Salary:", salary)
print("Experience:", experience, "years")

# Salary Category
if salary >= 75000:
    print("Salary Category: High")
elif salary >= 40000:
    print("Salary Category: Medium")
else:
    print("Salary Category: Entry Level")

# Promotion Eligibility
if experience >= 5:
    print("Promotion Eligible: Yes")
else:
    print("Promotion Eligible: No")

# Annual Bonus
if salary >= 75000 and experience >= 5:
    bonus = salary * 0.10
elif salary >= 40000:
    bonus = salary * 0.05
else:
    bonus = salary * 0.02

print("Annual Bonus:", bonus)
