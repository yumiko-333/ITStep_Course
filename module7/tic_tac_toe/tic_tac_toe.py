import os

os.system("cls")

# ХРЕСТИКИ НОЛИКИ


def create_board() -> list[list[str]]:
    board = [[" ", " ", " "], [" ", " ", " "], [" ", " ", " "]]
    return board


def display_board(board: list[list[str]]) -> None:
    for row in board:
        print(f"{row[0]}  | {row[1]} | {row[2]}")
        print("---+---+---")


def make_move(board: list[list[str]]) -> None:
    while True:
        row = int(input("Номер у рядку, куди поставити: "))

        if row > 3 or row < 1:
            print("Неправильний номер у рядку!")
            continue

        column = int(input("Номер стовпчика, куди поставити: "))

        if column > 3 or column < 1:
            print("Неправильний номер стовпчика!")
            continue

        row -= 1
        column -= 1

        if board[row][column] != " ":
            print("Клітинка зайнята")

        else:
            symbol = input("Поставте ваш символ (X or 0): ").upper()

            if symbol != "X" and symbol != "O":
                print("Ви ввели неправильний символ")

            else:
                board[row][column] = symbol
                break


def is_board_full(board: list[list[str]]) -> bool:
    pass


def check_winner(board: list[list[str]]) -> str:
    pass


def main() -> None:
    pass


main()
