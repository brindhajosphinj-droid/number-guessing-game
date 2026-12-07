"""Number Guessing Game.

Run the game:   python guess.py
Run the tests:  python -m unittest -v test_guess
"""
import random

# Each level has its own range and attempt limit.
# Halving needs 6 guesses for 1-50, 7 for 1-100 and 9 for 1-500 (see fair_attempts.md).
LEVELS = {
    "easy": {"low": 1, "high": 50, "attempts": 10},
    "medium": {"low": 1, "high": 100, "attempts": 8},
    "hard": {"low": 1, "high": 500, "attempts": 9},
}


def get_hint(secret, guess):
    """Returns "Too High", "Too Low" or "Correct"."""
    if guess > secret:
        return "Too High"
    if guess < secret:
        return "Too Low"
    return "Correct"


def parse_guess(text, low, high):
    """Returns the guess as an int, or None if text is not a whole number from low to high."""
    text = text.strip()
    if not text.isdecimal():  # rejects empty, letters, decimals, "1e3", "-5", "4 2"
        return None
    try:
        number = int(text)
    except ValueError:
        return None
    if number < low or number > high:
        return None
    return number


def play(level, secret=None):
    """Plays one game at the given level. secret is only passed by the tests.
    Returns the number of valid guesses used, or None if the player ran out of attempts."""
    settings = LEVELS[level]
    low, high, attempts = settings["low"], settings["high"], settings["attempts"]
    if secret is None:
        secret = random.randint(low, high)
    used = 0
    print(f"\n{level.title()} mode: {attempts} attempts.")
    while used < attempts:
        guess = parse_guess(input(f"Guess a number from {low} to {high}: "), low, high)
        if guess is None:
            print(f"Please enter a whole number from {low} to {high}.")
            continue  # invalid input does not use up an attempt
        used += 1
        hint = get_hint(secret, guess)
        if hint == "Correct":
            print(f"Correct! You won in {used} attempt(s).")
            return used
        print(f"{hint}  (attempts left: {attempts - used})")
    print(f"Out of attempts! The number was {secret}.")
    return None


def choose_level():
    """Asks until the player types a valid level name (any case)."""
    names = " / ".join(LEVELS)
    while True:
        for name, lv in LEVELS.items():
            print(f"  {name}: {lv['low']}-{lv['high']}, {lv['attempts']} attempts")
        choice = input(f"Choose a level ({names}): ").strip().lower()
        if choice in LEVELS:
            return choice
        print("Unknown level. Try again.\n")


def main():
    print("=== Number Guessing Game ===")
    try:
        while True:
            play(choose_level())
            if input("\nPlay again? (y/n): ").strip().lower() != "y":
                break
            print()
    except (KeyboardInterrupt, EOFError):
        print()
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
