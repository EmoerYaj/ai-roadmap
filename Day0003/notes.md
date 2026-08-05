# Day 3 Notes - Lists, Loops, and Functions

## Topics Covered
- Lists
- List Indexing
- for Loops
- while Loops
- Functions
- return
- random module

---

## What I Learned
- A list stores multiple values in one variable.
- List indexes start at 0, and the last index is len(list) - 1.
- A for loop iterates through a sequence or repeats a fixed number of times.
- A while loop keeps running until its condition becomes False.
- A function groups reusable code and can accept parameters.
- The random module can generate random numbers using random.randint() and can limit the range of it.
- Use break to exit a loop early.
- Plan the program's logic before writing code.
- Test different inputs to catch bugs and edge cases especially loop casses.

## Number Guessing Game

Features:
- Computer generates a random number.
- Player guesses the number.
- Program tells if the guess is too high or too low.
- Counts the number of guesses.
- Player can play again.

---

## Mistakes I Made

- Used `while true:` instead of `while True:`.
- Forgot to use the value returned by a function.
- Created an infinite loop because I never exited it.
- Used `<= len(list)` instead of `< len(list)`, causing an IndexError.
- Learned that `for animal in animals` assigns each item to the variable `animal`.

---

## Things to Remember

- `len(list)` is the number of items, not the last index.
- Lists start at index `0`.
- `for` loops stop automatically.
- `while` loops stop only when the condition becomes `False`.
- Functions help keep code organized and reusable.
- Test different inputs before considering a program finished.
