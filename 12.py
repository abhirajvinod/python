def calculator():
    a, b = int(input("A: ")), int(input("B: "))
    print("Add:", a+b, "Sub:", a-b, "Mul:", a*b)
def string_ops():
    s = input("String: ")
    print("Upper:", s.upper(), "Length:", len(s))
def number_utils():
    n = int(input("Number: "))
    print("Even" if n % 2 == 0 else "Odd")
def menu():
    while True:
        print("\n1.Calculator 2.String 3.Number 4.Exit")
        ch = int(input("Choice: "))
        if ch == 1: calculator()
        elif ch == 2: string_ops()
        elif ch == 3: number_utils()
        else: break
menu()