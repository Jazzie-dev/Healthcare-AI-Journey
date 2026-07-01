# Version 2 Goals:
# Add overtime
# Add night differential
# Add holiday pay

hours = float(input("How many hours did you work? "))
hourly_pay = float(input("Hourly wage: "))

if hours <= 40:
    gross_pay = hours * hourly_pay
else:
    overtime = hours - 40
    gross_pay = (40 * hourly_pay) + (overtime * hourly_pay * 1.5)

print()
print("------ PAYCHECK SUMMARY ------")
print("Hours:", hours)
print("Gross Pay: $", gross_pay)




