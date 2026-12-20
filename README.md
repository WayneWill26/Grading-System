# Grading System

A beginner Python 3 project that takes a student's module results and
calculates their overall degree classification.

## What it does

- Asks for the user's name and validates that it isn't empty
- Takes two results per module and calculates the module average
- Lets the user enter as many modules as they like
- Works out the overall average across all modules
- Prints the UK degree classification with the overall grade rounded to 2 decimal places:
  - 70+ : 1st class
  - 60-69 : 2:1
  - 50-59 : 2:2
  - 40-49 : 3rd
  - Below 40 : Fail

## Concepts used

- Variables, strings and numbers
- User input and type conversion (`input()`, `int()`)
- Boolean flags and relational operators
- `if / elif / else` control flow
- `while` and `for` loops with `break`
- Lists and `.append()`
- Functions with parameters and return values

## How to run

1. Install Python 3
2. Download or clone this repository
3. Run: `python grading_system.py`
4. Follow the prompts

## Possible improvements

- Input validation for non-numeric values and results outside 0-100
- Show the best and worst module using `max()` and `min()`
- Weighted modules
