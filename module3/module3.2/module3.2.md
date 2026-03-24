# Module 3.1: Iterative Loops and Logic Building

In Python, loops allow you to execute a block of code multiple times. This is incredibly useful for repetitive tasks, traversing data, and building complex logic.

---

## 1. The `for` Loop

A `for` loop is used for iterating over a sequence (such as a string, list, or dictionary) or a range of numbers.

### 1.1 Using `range()`
The `range()` function generates a sequence of numbers, which is perfect for running a loop a specific number of times.
- `range(stop)`: 0 up to (but not including) stop.
- `range(start, stop)`: start up to (but not including) stop.
- `range(start, stop, step)`: start to stop, skipping by step.

```python
# specific number of times
for i in range(5):
    print(i) # Prints 0, 1, 2, 3, 4

# start to stop
for count in range(1, 4):
    print("Count:", count) # Prints 1, 2, 3
```

### 1.2 Traversing Strings
Strings are sequences of characters, so you can loop through them one character at a time.

```python
word = "Python"
for letter in word:
    print(letter.upper()) 
# Output: P \n Y \n T \n H \n O \n N
```

### 1.3 Traversing Dictionaries
A dictionary holds key-value pairs. You can loop through just keys, just values, or both simultaneously using `.items()`.

```python
student_grades = {"Alice": 85, "Bob": 90, "Charlie": 78}

# By default, looping through a dictionary gives you the keys
for name in student_grades:
    print(name)

# To get keys and values, use .items()
for name, grade in student_grades.items():
    print(f"{name} scored {grade}")
```

---

## 2. The `while` Loop

A `while` loop repeatedly executes a block of code **as long as a given condition is True**. 

### 2.1 Basic Logic
```python
counter = 1
while counter <= 3:
    print("Counter is:", counter)
    counter += 1  # Don't forget to update the condition, or it runs forever!
```

### 2.2 Infinite Loops
If the condition of a `while` loop never becomes `False`, the loop will run forever. This is called an infinite loop. (Press `Ctrl+C` in your terminal to stop it if you run one accidentally!)

```python
# Example of an infinite loop (DO NOT RUN unless you have a way to break out)
# while True:
#     print("This will run forever!")
```

### 2.3 The `break` and `continue` Keywords
- `break`: Instantly exits the loop, completely ignoring the remaining iterations.
- `continue`: Skips the rest of the code in the *current* iteration and jumps right to the next loop iteration.

```python
# Using break
for num in range(1, 10):
    if num == 5:
        break  # Stops the loop when num is 5
    print(num) # Prints 1, 2, 3, 4

# Using continue
for num in range(1, 6):
    if num == 3:
        continue  # Skips printing 3
    print(num) # Prints 1, 2, 4, 5
```

---

## 3. Logic Building: Calculating and Accumulating

Loops are powerful tools when combined with variables kept outside the loop to calculate totals or find specific values.

### 3.1 Calculating Totals (Accumulation)
To calculate a total, initialize a "total" variable to 0 outside the loop, and add to it inside the loop.

```python
total_sum = 0
for i in range(1, 6): # Numbers 1 through 5
    total_sum += i    # Same as: total_sum = total_sum + i
    
print("Total sum:", total_sum) # Output: 15
```

### 3.2 Finding Max/Min Values
To find the largest or smallest number in a group, you can initialize a "max" or "min" variable and update it as you loop through the numbers.

```python
scores = [45, 88, 72, 95, 60]

highest_score = scores[0] # Assume the first item is the highest temporarily

for score in scores:
    if score > highest_score:
        highest_score = score # We found a new highest!

print("Highest score is:", highest_score) # Output: 95
```

---

## 📝 Practice Exercises

Create new files for these exercises (e.g., `exercise1.py` inside a `module3.1` folder).

### Exercise 1: Sum of First N Numbers
Ask the user for an integer `N`. Use a `for` loop and `range()` to calculate the sum of all numbers from 1 up to `N`. Print the final sum.

### Exercise 2: Multiplication Table
Ask the user for a number. Use a `for` loop to print the multiplication table (from 1 to 10) for that number.
*Example output for 5: "5 x 1 = 5", "5 x 2 = 10", etc.*

### Exercise 3: Dictionary Traversal
Given the following dictionary of items and their prices:
`cart = {"apple": 1.5, "banana": 0.5, "bread": 2.5, "milk": 3.0}`
Use a `for` loop to calculate the **total cost** of all the items in the cart. Prnt thie total.

### Exercise 4: The Guessing Game (While + Break)
Set a secret number variable (e.g., `secret = 7`). Use a `while True:` loop to keep asking the user to guess the number. 
- If they guess correctly, print a success message and use `break` to exit the loop. 
- If they guess incorrectly, tell them to try again.

### Exercise 5: Finding the Minimum Value
Ask the user to input 5 numbers, one by one, using a loop. Keep track of the *smallest* number they enter. Once the loop finishes, print the smallest number.
*(Hint: You can use a variable initialized to a very large number, or initialize it to the first number entered).*
