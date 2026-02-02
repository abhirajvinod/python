def calculate_bill(amount, tax_func):
    return amount + tax_func(amount)
def gst(amount):
    return amount * 0.18
def vat(amount):
    return amount * 0.12
bill1 = calculate_bill(1000, gst)
bill2 = calculate_bill(1000, vat)
print("GST Bill:", bill1)
print("VAT Bill:", bill2)