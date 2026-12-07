# Number Guessing Game

A command-line game in Python. The computer picks a secret number and gives "Too High" or "Too Low" hints until you guess it or run out of attempts. Choose from three difficulty levels.

## How to run it
Requirements: Python 3.10 or newer.
```
python guess.py
```

## How to play
- Pick a level: `easy`, `medium` or `hard` (any letter case works).
- Type a whole number in the range shown and press Enter.
- Letters, empty input, decimals and numbers outside the range are refused and do not use up an attempt.
- Win by guessing the number, or lose when the attempts run out (the game then shows the number).

| Level  | Range | Attempts |
|--------|-------|----------|
| Easy   | 1-50  | 10       |
| Medium | 1-100 | 8        |
| Hard   | 1-500 | 9        |

**Why these limits:** halving the range needs at most 6, 7 and 9 guesses for these ranges, so Easy and Medium leave spare attempts, while Hard is tight (a perfect player still wins).

## Tests
```
python -m unittest -v test_guess
```
```
Ran 6 tests in 0.001s

OK
```

## Sample game
```
=== Number Guessing Game ===
  easy: 1-50, 10 attempts
  medium: 1-100, 8 attempts
  hard: 1-500, 9 attempts
Choose a level (easy / medium / hard): easy

Easy mode: 10 attempts.
Guess a number from 1 to 50: abc
Please enter a whole number from 1 to 50.
Guess a number from 1 to 50: 25
Too High  (attempts left: 9)
Guess a number from 1 to 50: 12
Too Low  (attempts left: 8)
Guess a number from 1 to 50: 18
Too Low  (attempts left: 7)
Guess a number from 1 to 50: 21
Correct! You won in 4 attempt(s).

Play again? (y/n): n
Thanks for playing!
```

## What I learned
- Splitting a game into small functions (`get_hint`, `parse_guess`, `play`) makes it easy to test.
- Handling bad input with `try/except` and range checks keeps the game from crashing.
- Binary search (halving) shows how to choose fair attempt limits.
