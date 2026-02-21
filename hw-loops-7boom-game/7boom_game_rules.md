# 7-Boom Game Specification

## Objective
Create a Python program that evaluates a user-inputted integer based on the "7-Boom" rules.
Keep playing until user enter 0. If entered 0, ask "do you want to exit? y/n. For Y - exit, for n - continue to play

## Rules
1. **User Input**: Prompt the user to enter an integer.
2. **Zero Check**: If the number is `0`, print: `0 - out of game, not supported`.
3. **Boom Conditions**: A number is a "Boom" if:
   - It is divisible by 7 (e.g., `num % 7 == 0`).
   - It contains the digit 7 (e.g., `'7'` is in the string representation of the number).
4. **Output**:
   - If it is a "Boom" number: Print `Boom!`.
   - Otherwise: Print `loozer! try again :(`.

## Example Test Cases
| Input | Expected Output | Reason |
| :--- | :--- | :--- |
| 7 | `Boom!` | Divisible by 7 |
| 14 | `Boom!` | Divisible by 7 |
| 56 | `Boom!` | Divisible by 7 |
| 1731 | `Boom!` | Contains the digit 7 |
| 9 | `loozer! try again :(` | Not divisible by 7, no digit 7 |
| -14 | `Boom!` | Divisible by 7 |
