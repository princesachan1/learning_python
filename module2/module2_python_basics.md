# Module 2: Python Basics & Syntax

Welcome to Module 2! In this module, we will dive into the core building blocks of Python. By the end of this module, you will understand how to store data, what kinds of data you can work with, how to perform operations on that data, and how to interact with the user.

---

## 1. Variables

### What is a Variable?
A variable is like a container or a storage box in your computer's memory. You give the box a name, and you can put different values (data) inside it. In Python, you don't need to explicitly declare a variable before using it; it is created the moment you assign a value to it.

### Declaration Rules
When naming your "storage boxes" (variables), you must follow these rules:
1. **Valid Characters**: Variable names can only contain letters (a-z, A-Z), numbers (0-9), and underscores (`_`).
2. **Start Rule**: A variable name MUST start with a letter or an underscore. It CANNOT start with a number. (e.g., `1variable` is invalid, but `variable1` or `_variable` is valid).
3. **Case Sensitivity**: `Age`, `age`, and `AGE` are three different variables.
4. **No Spaces**: Variables cannot contain spaces. Use underscores to separate words (e.g., `my_variable_name` - this is called snake_case, which is the standard in Python).

### Keywords
Keywords are reserved words in Python that have special meanings. Because Python uses them to understand the structure of your code, **you cannot use keywords as variable names**.
Examples of keywords include: `if`, `else`, `while`, `for`, `True`, `False`, `None`, `import`, `def`, `class`, `return`, `and`, `or`, `not`.

### Assignment Operators
The assignment operator is the equals sign `=`. It is used to assign the value on the right side to the variable on the left side.

```python
# Standard assignment
age = 25 
name = "Alice"

# Multiple assignments in one line (assigning different values to different variables)
x, y, z = 10, 20, 30

# Chain assignment (assigning the same value to multiple variables)
a = b = c = 100

# Compound assignment operators (perform an operation and assign back)
count = 5
count += 1  # This is the same as: count = count + 1 (count becomes 6)
count -= 2  # Same as: count = count - 2 (count becomes 4)
```

---

## 2. Data Types

Data types tell Python what kind of data you are working with. Different data types behave differently.

### Literals
A "literal" is the actual, raw data value you type directly into your code. For instance, in `age = 25`, `25` is an integer literal.

### Primitive Types
These are the most basic types of data built into Python:

1. **`int` (Integer)**: Whole numbers without a decimal point. They can be positive, negative, or zero.
   ```python
   score = 100
   temperature = -5
   ```

2. **`float` (Floating-point number)**: Numbers with a decimal point.
   ```python
   pi = 3.14159
   price = 19.99
   ```

3. **`str` (String)**: A sequence of characters (text). Strings must be enclosed in single quotes (`'...'`) or double quotes (`"..."`).
   ```python
   message = "Hello, World!"
   letter = 'A'
   ```

4. **`bool` (Boolean)**: Represents a truth value. It can only be one of two values: `True` or `False`. (Note the capital 'T' and 'F'). Booleans are often the result of comparisons.
   ```python
   is_learning_python = True
   is_raining = False
   ```

### Type Conversion (Casting)
Sometimes you need to change a value from one data type to another. 

- **Implicit Conversion**: Python automatically converts types behind the scenes. For example, adding an `int` and a `float` results in a `float`.
  ```python
  x = 5       # int
  y = 2.5     # float
  result = x + y  # result is 7.5 (float)
  ```

- **Explicit Conversion (Casting)**: You manually change the type using built-in functions: `int()`, `float()`, `str()`, `bool()`.
  ```python
  # String to integer
  age_string = "30"
  age_int = int(age_string) # Becomes 30
  
  # Integer to float
  num = 10
  num_float = float(num) # Becomes 10.0
  
  # Number to string
  pi_val = 3.14
  pi_str = str(pi_val) # Becomes "3.14"
  ```
  *Note: Trying to convert a non-numeric string like `"Hello"` to an `int` will result in an error!*

---

## 3. Operators

Operators are special symbols used to perform operations on variables and values.

### Arithmetic Operators
Used to perform common mathematical operations:
- `+` (Addition): `5 + 3` results in `8`
- `-` (Subtraction): `5 - 3` results in `2`
- `*` (Multiplication): `5 * 3` results in `15`
- `/` (Division): `10 / 2` results in `5.0` *(Standard division always returns a float)*
- `//` (Floor Division / Integer Division): `10 // 3` results in `3` *(Divides and rounds down to the nearest whole number)*
- `%` (Modulus / Remainder): `10 % 3` results in `1` *(Returns the remainder of division)*
- `**` (Exponentiation): `2 ** 3` results in `8` *(2 to the power of 3)*

### Comparison Operators
Used to compare two values. They always result in a Boolean (`True` or `False`).
- `==` (Equal to): `5 == 5` is `True` *(Note: `==` compares, `=` assigns)*
- `!=` (Not equal to): `5 != 3` is `True`
- `>` (Greater than): `5 > 3` is `True`
- `<` (Less than): `5 < 3` is `False`
- `>=` (Greater than or equal to): `5 >= 5` is `True`
- `<=` (Less than or equal to): `5 <= 3` is `False`

### Logical Operators
Used to combine conditional statements:
- `and`: Returns `True` if BOTH statements are true. `(5 > 3 and 10 > 5)` is `True`.
- `or`: Returns `True` if AT LEAST ONE statement is true. `(5 > 3 or 5 < 1)` is `True`.
- `not`: Reverses the result. Returns `False` if the result is true. `not(5 > 3)` is `False`.

### Precedence and Associativity
If you have a complex mathematical expression, Python follows the **order of operations** (similar to PEMDAS in math).
1. `()` Parentheses (highest priority)
2. `**` Exponentiation
3. `*`, `/`, `//`, `%` (Multiplication/Division group)
4. `+`, `-` (Addition/Subtraction)
5. Comparison operators (`==`, `<`, `>`, etc.)
6. `not`, `and`, `or` (Logical operators)

**Associativity**: When operators have the same precedence (e.g., multiplication and division), Python evaluates them from **left to right**. The exception is exponentiation (`**`), which is evaluated right to left.

---

## 4. Interaction

### Taking User Input via `input()`
You can make your programs interactive by asking the user for input using the `input()` function.

```python
# The string inside input() is the prompt shown to the user
name = input("Enter your name: ")
print("Hello, " + name + "!")
```

**CRITICAL NOTE**: The `input()` function **always** returns the user's input as a **string (`str`)**, even if they type a number. If you need to do math with the input, you must cast it!

```python
# Incorrect (will cause an error or unexpected behavior if you try to add):
age_str = input("Enter your age: ") 
# Correct:
age = int(input("Enter your age: "))
next_year_age = age + 1
print("Next year you will be", next_year_age)
```

### Basic Numeric Functions
Python has built-in functions useful for math:
- `abs(x)`: Returns the absolute (positive) value of a number. `abs(-10)` is `10`.
- `pow(x, y)`: Same as `x ** y`. `pow(2, 3)` is `8`.
- `round(x, n)`: Rounds a number `x` to `n` decimal places. If `n` is omitted, it rounds to the nearest integer. `round(3.14159, 2)` is `3.14`.
- `min(x, y, z...)`: Returns the smallest item. `min(5, 10, 2)` is `2`.
- `max(x, y, z...)`: Returns the largest item. `max(5, 10, 2)` is `10`.

---

## 5. Practice Exercises

Open a new Python file and try to write code to solve these problems.

### Exercise 1: Information Gathering
1. Create a program that uses `input()` to ask the user for their:
   - First name
   - Last name
   - Birth year
2. Calculate their approximate current age using the arithmetic subtraction operator (e.g., `2024 - birth_year`). Remember to convert `birth_year` to an `int`!
3. Print a greeting message that includes their full name and age using string concatenation or normal `print()` arguments.

### Exercise 2: Temperature Converter
1. Ask the user to input a temperature in Celsius.
2. Convert it to a `float`.
3. Calculate the Fahrenheit equivalent using the formula: `F = (C * 9/5) + 32`
4. Use the `round()` function to round the result to 2 decimal places.
5. Print the result.

### Exercise 3: Even or Odd?
1. Ask the user for a whole number.
2. Convert it to an `int`.
3. Use the modulus operator (`%`) to find the remainder when divided by `2`.
4. Create a boolean variable (`is_even`) that checks if the remainder `== 0`.
5. Print the boolean variable. (If it prints `True`, the number was even. If `False`, it was odd).

### Exercise 4: Area of a Circle
1. Ask the user for the radius of a circle (can be a decimal, so cast to `float`).
2. Calculate the area using the formula: `Area = 3.14159 * (radius ** 2)`
3. Print the area.

***Happy Coding! Practice these concepts to build a strong foundation before moving on to the next module.***
