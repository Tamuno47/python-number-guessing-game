# Python Number Guessing Game

# Project Overview

The Python Number Guessing Game is a simple interactive command-line game developed using Python.

The game generates a random secret number between 0 and 99, and challenges the player to guess the correct number within 10 attempts.

Players receive helpful feedback after each guess, including proximity hints indicating how close they are to the secret number.

The game also features a scoring system and replay functionality.

This project is part of my practical programming development journey, where I apply Python concepts through hands-on projects.


# How to Play

1. Run the Python application.
2. The game generates a random secret number between 0 and 99.
3. Enter your guess when prompted.
4. The game provides feedback indicating whether your guess is too high or too low.
5. Additional hints tell you how close your guess is to the secret number.
6. Try to find the correct number within 10 valid attempts.
7. Earn a score based on the number of attempts used.
8. Choose whether to play another round or exit.


# Game Rules

- The secret number is randomly generated between 0 and 99.
- Players have a maximum of 10 valid attempts per round.
- Guesses must be whole numbers between 0 and 99.
- Non-numeric entries are rejected.
- Numbers outside the permitted range are rejected.
- Invalid entries do not consume an attempt.
- Players receive feedback after every valid incorrect guess.


# Hint System

The game uses four proximity levels to help players estimate how close they are to the secret number.

Difference          | Hint 

1–5                 | Very Close
6–15                | Getting close
16–30               | Getting Warmer 
31–99               | Far away

The game also displays:

- Too High: Your guess is greater than the secret number.
- Too Low: Your guess is smaller than the secret number.


# Scoring System

Players earn points based on how quickly they guess the secret number.

The scoring formula is:

`Score = 100 - ((Attempts - 1) × 10)`

A correct guess on the first attempt earns 100 points. Each unsuccessful valid attempt reduces the potential score by 10 points.

Players who guess correctly on their tenth attempt earn 10 points.


# Technologies Used

- Python 3
- Python Standard Library (`random` module)


# Python Concepts Practiced

This project provides practical experience with:

- Variables and data types.
- Functions.
- While loops.
- Conditional statements.
- User input and input validation.
- Exception handling (`try` and `except`).
- Random number generation.
- Mathematical operations.
- Boolean expressions.
- String formatting.


# How to Run the Game

Requirements

- Python 3 installed on your computer.


# Instructions

1. Clone or download this repository.
2. Open the project folder in your code editor.
3. Open the Python game file.
4. Run the application using Python.

# Current Development Status

The game currently supports random number generation, input validation, proximity hints, high/low feedback, a ten-attempt limit, scoring and replay functionality.

Further improvements and refinements may be introduced as development continues.

Author

Tamuno Godfrey

GitHub: tamuno47
GitHub URL: https://github.com/Tamuno47
