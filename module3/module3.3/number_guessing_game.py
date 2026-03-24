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
