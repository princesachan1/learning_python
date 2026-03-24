price = int(input("enter a number: "))
discounted_price = price - (price/100 * 10) if price > 50 else price
print(discounted_price)