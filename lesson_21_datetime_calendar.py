
# Lesson 21: Python DateTime and Calendar

from datetime import datetime, date, time, timedelta

# Example 1: Current Date and Time

current_datetime = datetime.now()

print("Current Date and Time:", current_datetime)
print("Current Date:", date.today())


# Example 2: Date Formatting

today = datetime.now()

print("Date:", today.strftime("%d-%m-%Y"))
print("Date:", today.strftime("%d/%m/%Y"))
print("Month:", today.strftime("%B"))
print("Year:", today.strftime("%Y"))
print("Day:", today.strftime("%A"))


# Example 3: Production Batch Age

production_date = date(2026, 12, 10)
today = date.today()

batch_age = today - production_date

print("Production Date:", production_date)
print("Today's Date:", today)
print("Batch Age:", batch_age.days, "Days")


# Example 4: Expected Dispatch Date

production_date = date(2026, 12, 10)

dispatch_date = production_date + timedelta(days=15)

print("Production Date:", production_date)
print("Expected Dispatch Date:", dispatch_date)


# Example 5: Python Calendar Module

import calendar

year = 2026
month = 12

print("\n--- PRODUCTION PLANNING CALENDAR ---")

print(calendar.month(year, month))

# Check leap year
print("Is Leap Year:", calendar.isleap(year))

# Number of days in month
days = calendar.monthrange(year, month)[1]

print("Total Days in Month:", days)
