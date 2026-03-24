# Exercise 4: The Guessing Game

secret = 7

while True:
    n = int(input("Enter a number: "))
    if n == secret:
        print("Success! You guessed it!")
        break
    else:
        print("Try again")