import os

os.system("cls")

# ХРЕСТИКИ НОЛИКИ


def create_board() -> list[list[str]]:
    board = [[" ", " ", " "], [" ", " ", " "], [" ", " ", " "]]
    return board


def display_board(board: list[str]) -> None:
    for row in board:
        print(f"{row[0]}  | {row[1]} | {row[2]}")
        print("---+---+---")


def make_move(board: list[str]) -> None:
    pass


def is_board_full(board: list[str]) -> bool:
    pass


def check_winner(board: list[str]) -> bool:
    pass


def main() -> None:
    pass


main()
