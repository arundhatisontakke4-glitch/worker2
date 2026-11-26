emp_name=input("Enter employee name: ")
daily_wage=int(input("Enter daily wage: "))
working_days=int(input("Enter number of working days: "))

total=daily_wage*working_days
total=total+200
print("Employee Name:", emp_name)
print("Total Salary:", total)