
# Tic-Tac-Toe

A simple console-based Tic-Tac-Toe game written in Python.

## Description

Tic-Tac-Toe is a classic two-player game played on a 3x3 grid. Players take turns choosing a cell and placing their symbol (`X` or `O`).

The goal is to get three identical symbols in a row, column, or diagonal.

## Features

- 3x3 game board.
- Player chooses a symbol (`X` or `O`) for each move.
- Input validation for row and column numbers.
- Prevents players from selecting occupied cells.
- Checks for a winner after every move.
- Detects a draw when the board is full.

## Requirements

- Python 3.10 or newer.

## How to Run

1. Clone this repository:

   ```bash
   git clone <repository-url>
   ```

2. Navigate to the project directory:

   ```bash
   cd tic-tac-toe
   ```

3. Run the game:

   ```bash
   python tic_tac_toe.py
   ```

## How to Play

1. The game starts with an empty 3x3 board.
2. Enter the row number (1–3).
3. Enter the column number (1–3).
4. Choose your symbol (`X` or `O`).
5. Continue making moves until someone wins or the game ends in a draw.

## Winning Condition

A player wins when they place three identical symbols in:

- A horizontal row.
- A vertical column.
- A diagonal.

If all cells are occupied and nobody wins, the game ends in a draw.

## Project Structure

```text
tic-tac-toe/
│
├── tic_tac_toe.py
└── README.md
```

## Author

Eugene K. (github -- yumiko-333)
Created as a Python learning project.