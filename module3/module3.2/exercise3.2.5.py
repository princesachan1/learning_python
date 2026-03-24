smallest= None
for i in range(1,6):
    n=int(input(f"enter a number {i}: "))
    if smallest is None or n<smallest:
        smallest=n
print(smallest)