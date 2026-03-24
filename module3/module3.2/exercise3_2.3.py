cart = {"apple": 15, "banana": 5, "bread": 25, "milk": 30}
total = 0
for item,price in cart.items():
    total += price
print(total)