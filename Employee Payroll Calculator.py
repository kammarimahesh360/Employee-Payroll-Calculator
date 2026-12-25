
# Employee Payroll Calculator

# Employee Details
name = "Mahesh"
employee_id = 101
department = "IT"
basic_salary = 30000

# Calculate Allowances
def calculate_allowances(salary):
    hra = salary * 0.20
    da = salary * 0.10
    total_allowances = hra + da
    return total_allowances

# Calculate Deductions
def calculate_deductions(salary):
    if salary >= 30000:
        tax = salary * 0.10
    elif salary >= 20000:
        tax = salary * 0.05
    else:
        tax = 0

    pf = salary * 0.12
    return tax + pf

# Calculate Salary
allowances = calculate_allowances(basic_salary)
deductions = calculate_deductions(basic_salary)
gross_salary = basic_salary + allowances
net_salary = gross_salary - deductions

# Store Details
employee = {"Name": name, "ID": employee_id, "Department": department}
salary_details = [basic_salary, allowances, deductions]

# Display Payroll
print("===== EMPLOYEE PAYROLL =====")
for key, value in employee.items():
    print(key, ":", value)

print("Basic Salary:", basic_salary)
print("Allowances:", allowances)
print("Deductions:", deductions)
print("Gross Salary:", gross_salary)
print("Net Salary:", net_salary)

# Check Salary Status
if net_salary > 0:
    print("Salary Status: Valid")
else:
    print("Salary Status: Invalid")

# Repeat Payroll Message
count = 1
while count <= 2:
    print("Payroll Completed")
    count = count + 1
