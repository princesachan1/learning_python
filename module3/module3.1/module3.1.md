# Module 3: Conditional Statements in Python

Conditional statements allow your Python programs to make decisions and execute different blocks of code based on certain conditions. In Python, this is achieved using `if`, `elif`, and `else` statements.

---

## 1. The `if` Statement

The `if` statement is the simplest form of decision-making. It checks a condition (an expression that evaluates to `True` or `False`), and if the condition is `True`, the indented block of code beneath it is executed. If it's `False`, the block is skipped.

### Syntax
```python
if condition:
    # Code to execute if condition is True
```

### Example
```python
age = 20

if age >= 18:
    print("You are eligible to vote.")
    # Output: You are eligible to vote.
```

---

## 2. The `if-else` Statement

The `if-else` statement provides an alternative path of execution. If the `if` condition is `True`, its block runs. If the condition is `False`, the `else` block runs.

### Syntax
```python
if condition:
    # Code if condition is True
else:
    # Code if condition is False
```

### Example
```python
temperature = 15

if temperature > 25:
    print("It's a warm day.")
else:
    print("It's not very warm today.")
    # Output: It's not very warm today.
```

---

## 3. The `if-elif-else` Statement

When you have multiple conditions to check, you use the `if-elif-else` chain. `elif` stands for "else if". Python will evaluate the conditions one by one from top to bottom. As soon as one condition is `True`, its block executes, and the rest of the chain is bypassed. The `else` block acts as a catch-all if none of the preceding conditions are met (the `else` block is optional).

### Syntax
```python
if condition1:
    # Code if condition1 is True
elif condition2:
    # Code if condition1 is False and condition2 is True
elif condition3:
    # Code if condition1 and 2 are False, and condition3 is True
else:
    # Code if ALL above conditions are False
```

### Example
```python
marks = 85

if marks >= 90:
    print("Grade: A")
elif marks >= 80:
    print("Grade: B")  # This block will execute
elif marks >= 70:
    print("Grade: C")
else:
    print("Grade: F")
```

---

## 4. Nested Conditionals

You can place an `if`, `if-else`, or `if-elif-else` statement inside another one. This is called nesting and is useful for checking multiple conditions sequentially. 

**Note:** Be careful with indentation when nesting, as Python uses indentation to define code blocks.

### Example
```python
num = 15

if num >= 0:
    if num == 0:
        print("The number is zero.")
    else:
        print("The number is positive.")
else:
    print("The number is negative.")
    
# Output: The number is positive.
```

---

## 5. The Ternary Operator (Conditional Expression)

Python provides a concise way to write simple `if-else` statements in a single line using conditional expressions, often referred to as the ternary operator.

### Syntax
```python
value_if_true if condition else value_if_false
```

### Example
```python
age = 16
status = "Adult" if age >= 18 else "Minor"

print(status) 
# Output: Minor
```

---

## 📝 Practice Exercises

Create a new file for each exercise (e.g., `exercise1.py`, `exercise2.py` inside a `module3` folder) and try writing the code.

### Exercise 1: Even or Odd
Write a program that asks the user to input an integer. Use an `if-else` statement to check if the number is even or odd and print the result.
*(Hint: Use the modulo operator `%`)*

### Exercise 2: Grading System
Write a program that takes a student's score (0-100) as input and outputs their grade using an `if-elif-else` block:
- 90 and above: A
- 80 to 89: B
- 70 to 79: C
- 60 to 69: D
- Below 60: F

### Exercise 3: Leap Year Checker
Write a program that asks for a year and determines if it is a leap year. 
*A year is a leap year if:*
- It is divisible by 4, **and**
- It is NOT divisible by 100, **unless** it is also divisible by 400.
*(Hint: You will need to use nested conditionals or logical operators `and`/`or`)*

### Exercise 4: Largest of Three
Write a program that takes three numbers as input from the user and uses nested `if` statements or `elif` to find and print the largest of the three numbers.

### Exercise 5: Ternary Operator Practice
Write a program that asks the user for the price of an item. Using the ternary operator, apply a 10% discount if the price is over $50, otherwise, apply no discount. Print the final price.
