# Guess the Number

A console game in Python where the program picks a secret number and you
try to guess it. After each guess, it tells you if your number is higher or
lower than the secret one. The program messages are in Spanish.

## How to run

```
python guess-number.py
```

## How it works

1. Choose a difficulty, which sets the range of the secret number:
   - Easy (F): 1 to 50
   - Normal (N): 1 to 100
   - Hard (D): 1 to 250
   - Extreme (X): 1 to 1000
2. Guess a number. The game tells you if it is higher or lower.
3. Keep guessing until you find it. You start with 10,000 points and lose 100 for each wrong guess.
4. At the end you see your final score and total attempts.

## What I practiced

- `import random` and `random.randint()`
- Nested `while` loops
- Input validation with `try` / `except`
- Using `time.sleep()` to pace the game
- Score and attempts counters
