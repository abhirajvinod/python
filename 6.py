def input_units():
    return int(input("Enter units consumed: "))
def calculate_bill(units):
    if units <= 100:
        return units * 2
    elif units <= 300:
        return (100 * 2) + (units - 100) * 3
    else:
        return (100 * 2) + (200 * 3) + (units - 300) * 5
def bill_summary(units, bill):
    print("Units Consumed:", units)
    print("Total Bill: ₹", bill)
units = input_units()
bill = calculate_bill(units)
bill_summary(units, bill)