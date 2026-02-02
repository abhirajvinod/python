emp = {}
def add_emp(id, name, sal):
    emp[id] = sal
def final_salary(sal, bonus=0, ded=0):
    return sal + bonus - ded
def report():
    for i, s in emp.items():
        print(i, "Salary:", s)
add_emp(1, "A", final_salary(30000, 5000, 2000))
add_emp(2, "B", final_salary(35000, 3000, 1000))
report()