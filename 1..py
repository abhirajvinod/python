def emp_details():
    return input("Name: "), float(input("Basic Salary: "))
def gross_salary(basic):
    return basic + basic*0.2 + basic*0.1
def deductions(gross):
    return gross * 0.17
def display(name, basic, gross, ded, net):
    print("\nName:", name)
    print("Net Salary:", net)
name, basic = emp_details()
gross = gross_salary(basic)
ded = deductions(gross)
net = gross - ded
display(name, basic, gross, ded, net)