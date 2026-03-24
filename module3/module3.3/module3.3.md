# Module 3.3: Mini-Games — Putting It All Together

Now that you've learned conditionals, loops, `break`/`continue`, and how to work with `random`, it's time to combine everything into small, fun projects. Building mini-games is one of the best ways to solidify your programming skills because you have to think about **user input**, **game logic**, **loops**, and **output** all at once.

---

## Project 1: Number Guessing Game

### 🧩 The Problem

Build a command-line game where:
1. The computer picks a **random secret number** between 1 and 100.
2. The player repeatedly guesses the number.
3. After each guess, the game tells the player if their guess is **too high**, **too low**, or **correct**.
4. When the player guesses correctly, the game congratulates them and tells them **how many attempts** it took.
5. **Bonus:** Give the player a limited number of attempts (e.g., 7). If they run out, reveal the secret number.

### 🧠 Concepts You'll Use
- `import random` and `random.randint()`
- `while` loop (to keep the game running)
- `if-elif-else` (to compare the guess)
- `break` (to exit the loop on a correct guess)
- `input()` and `int()` (to get the player's guess)
- A counter variable (to track attempts)

### 🔍 Think Before You Code

Before looking at the solution, try to plan your approach:
1. How will you generate the secret number?
2. What kind of loop will you use, and what's the exit condition?
3. How will you track the number of attempts?
4. How will you handle invalid input (e.g., the user types a word instead of a number)?

---

### ✅ Solution: `number_guessing_game.py`

```python
import random

def play_game():
    """A number guessing game with limited attempts."""
    
    secret_number = random.randint(1, 100)
    max_attempts = 7
    attempts = 0

    print("=" * 40)
    print("  🎯 NUMBER GUESSING GAME")
    print("=" * 40)
    print(f"\nI'm thinking of a number between 1 and 100.")
    print(f"You have {max_attempts} attempts to guess it!\n")

    while attempts < max_attempts:
        # --- Get the player's guess ---
        try:
            guess = int(input(f"Attempt {attempts + 1}/{max_attempts} — Enter your guess: "))
        except ValueError:
            print("⚠️  That's not a valid number. Please enter an integer.\n")
            continue  # Don't count an invalid input as an attempt

        attempts += 1  # Count this as a valid attempt

        # --- Compare the guess to the secret number ---
        if guess < secret_number:
            print("📉 Too low!")
        elif guess > secret_number:
            print("📈 Too high!")
        else:
            print(f"\n🎉 Congratulations! You guessed it in {attempts} attempt(s)!")
            break  # Exit the loop — the player won
        
        # --- Show remaining attempts ---
        remaining = max_attempts - attempts
        if remaining > 0:
            print(f"   ({remaining} attempt(s) remaining)\n")
    else:
        # This 'else' belongs to the 'while' loop.
        # It runs ONLY if the loop ended naturally (not via 'break').
        print(f"\n😞 Out of attempts! The secret number was {secret_number}.")

    print("\nThanks for playing!")

# --- Run the game ---
play_game()
```

### 🔬 Code Breakdown

| Line / Block | What It Does |
|---|---|
| `random.randint(1, 100)` | Picks a random integer from 1 to 100 (inclusive). |
| `while attempts < max_attempts:` | Keeps the game running until the player runs out of attempts. |
| `try: ... except ValueError:` | Catches invalid input (e.g., letters) so the game doesn't crash. |
| `continue` | Skips the rest of the loop body, letting the player re-enter without losing an attempt. |
| `break` | Exits the loop immediately when the player guesses correctly. |
| `while ... else:` | The `else` block on a `while` loop runs **only if the loop completed without a `break`** — perfect for the "you lost" message. |

---

## Project 2: Dice Rolling Simulator

### 🧩 The Problem

Build a command-line dice simulator where:
1. The player can roll **one or two dice**.
2. Each die shows a random number from **1 to 6**.
3. If two dice are rolled, show each die's value **and** the total.
4. After each roll, ask the player if they want to **roll again** or **quit**.
5. **Bonus:** Keep track of the roll history and show stats (total rolls, average) when the player quits.

### 🧠 Concepts You'll Use
- `import random` and `random.randint()`
- `while True:` with `break`
- `if-else` (to handle dice count choice)
- `input()` (to interact with the player)
- Lists (to store roll history)
- `sum()` and `len()` (for statistics)

### 🔍 Think Before You Code

Before looking at the solution, plan your approach:
1. How do you simulate a single die roll?
2. How will you let the user choose between 1 or 2 dice?
3. What data structure can store the history of all rolls?
4. How will you calculate the average at the end?

---

### ✅ Solution: `dice_simulator.py`

```python
import random

def roll_die():
    """Simulates rolling a single six-sided die."""
    return random.randint(1, 6)

def display_die(value):
    """Returns a simple ASCII art representation of a die face."""
    faces = {
        1: "[ . ]",
        2: "[. .]",
        3: "[.·.]",
        4: "[:.:]",
        5: "[:·:]",
        6: "[:::]",
    }
    return faces.get(value, "[???]")

def play_dice():
    """Main dice rolling simulator with history tracking."""

    roll_history = []  # Stores the total of each roll

    print("=" * 40)
    print("  🎲 DICE ROLLING SIMULATOR")
    print("=" * 40)

    while True:
        # --- Ask how many dice to roll ---
        dice_count = input("\nRoll 1 or 2 dice? (enter 1 or 2): ").strip()

        if dice_count == "1":
            result = roll_die()
            print(f"\n  {display_die(result)}  →  You rolled a {result}!")
            roll_history.append(result)

        elif dice_count == "2":
            die1 = roll_die()
            die2 = roll_die()
            total = die1 + die2
            print(f"\n  {display_die(die1)}  {display_die(die2)}  →  {die1} + {die2} = {total}")
            roll_history.append(total)

        else:
            print("⚠️  Please enter 1 or 2.")
            continue  # Skip the "roll again?" question

        # --- Ask if the player wants to continue ---
        again = input("\nRoll again? (y/n): ").strip().lower()
        if again != "y":
            break

    # --- Show statistics ---
    if roll_history:
        print("\n" + "=" * 40)
        print("  📊 YOUR ROLL STATS")
        print("=" * 40)
        print(f"  Total rolls      : {len(roll_history)}")
        print(f"  All results      : {roll_history}")
        print(f"  Highest roll     : {max(roll_history)}")
        print(f"  Lowest roll      : {min(roll_history)}")
        print(f"  Average roll     : {sum(roll_history) / len(roll_history):.2f}")

    print("\nThanks for playing! 🎲")

# --- Run the simulator ---
play_dice()
```

### 🔬 Code Breakdown

| Line / Block | What It Does |
|---|---|
| `roll_die()` | A reusable function that returns a random number from 1–6. |
| `display_die(value)` | Uses a dictionary to map die values to simple ASCII art. |
| `roll_history = []` | An empty list that will store the total of every roll. |
| `while True:` | An infinite loop — the game runs until the player decides to quit. |
| `.strip().lower()` | Cleans up user input by removing whitespace and converting to lowercase. |
| `roll_history.append(result)` | Adds the roll result to the history list for tracking. |
| `sum() / len()` | Built-in functions used together to calculate the average. |
| `:.2f` | A format specifier that shows a float rounded to 2 decimal places. |

---

## 🧪 Key Takeaways

1. **`while True` + `break`** is a common pattern for games and interactive programs — the loop runs until a specific exit condition is met inside.
2. **`try-except`** prevents your program from crashing on bad input. Always validate user input in interactive programs.
3. **`while-else`** is a lesser-known Python feature: the `else` block runs only if the loop *didn't* exit via `break`.
4. **Functions** (`def`) help you organize your code into reusable, readable blocks. Even in small scripts, they make the code easier to understand.
5. **Lists** are perfect for storing a history of events (rolls, scores, etc.) so you can compute statistics later.

---

## 📝 Practice Exercises

Try modifying and extending the projects above:

### Exercise 1: Difficulty Levels (Number Guessing)
Modify the Number Guessing Game to let the player choose a difficulty:
- **Easy:** Number between 1–50, 10 attempts.
- **Medium:** Number between 1–100, 7 attempts.
- **Hard:** Number between 1–200, 5 attempts.

### Exercise 2: Replay Feature (Number Guessing)
After the game ends (win or lose), ask the player if they want to play again. If yes, start a new round with a new secret number. Use a `while` loop to wrap the entire game.

### Exercise 3: Dice Game — "Sevens"
Using the dice simulator as a base, create a simple game:
- The player rolls **two dice** each turn.
- If the total is **7**, they **win** and the game ends.
- If the total is **2** or **12**, they **lose** and the game ends.
- Any other total, they roll again.
- Track and display the number of rounds played.

### Exercise 4: High-Low Dice Bet
Create a dice game where:
- The player bets whether the next roll of two dice will be **High (8–12)**, **Low (2–6)**, or **Seven (7)**.
- If they guess correctly, print "You win!". Otherwise, print "You lose!".
- Let them play multiple rounds and track their win/loss record.
