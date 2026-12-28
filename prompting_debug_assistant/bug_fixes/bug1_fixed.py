def calculate_total(price, quantity):
    total = price * quantity
    return total


price = 20
quantity = 3

if quantity > 0:
    result = calculate_total(price, quantity)
    print("Total:", result)
else:
    print("Invalid quantity")
