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
