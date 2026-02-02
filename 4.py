cart = {}
def add_item(item, price, qty):
    cart[item] = price * qty
def remove_item(item):
    cart.pop(item, "Item not found")
def total_bill():
    return sum(cart.values())
def discount(total, d):
    return total - total * d / 100
add_item("Apple", 50, 2)
add_item("Milk", 30, 1)
remove_item("Milk")
t = total_bill()
print("Total:", t)
print("After Discount:", discount(t, 10))