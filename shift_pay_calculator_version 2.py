# Version 2 Goals:
# Add overtime
# Add night differential
# Add holiday pay

hours = float(input("How many hours did you work? "))
hourly_pay = float(input("Hourly wage: "))

if hours <= 40:
    regular_pay = hours * hourly_pay
    overtime_pay = 0
else:
    overtime_hours = hours - 40
    regular_pay = 40 * hourly_pay
    overtime_pay = overtime_hours * hourly_pay * 1.5
    gross_pay = regular_pay + overtime_pay

print()
print("------ PAYCHECK SUMMARY ------")
print("Hours:", hours)
print("Regular Pay: $", regular_pay)
print("Overtime Pay: $", overtime_pay)
print("Gross Pay: $", gross_pay)