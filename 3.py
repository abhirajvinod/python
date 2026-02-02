balance = 0
def deposit(amount):
    global balance
    balance += amount
    print("Deposited:", amount)
def withdraw(amount):
    global balance
    if amount <= balance:
        balance -= amount
        print("Withdrawn:", amount)
    else:
        print("Insufficient balance")
def check_balance():
    print("Current Balance:", balance)
deposit(1000)
withdraw(300)
check_balance()