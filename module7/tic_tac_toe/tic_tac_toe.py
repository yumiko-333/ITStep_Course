import os

os.system("cls")

# ХРЕСТИКИ НОЛИКИ


def create_board() -> list[list[str]]:
    """
    Створює та повертає порожнє ігрове поле розміром 3x3.

    :return: Порожнє ігрове поле.
    """
    board = [[" ", " ", " "], [" ", " ", " "], [" ", " ", " "]]
    return board


def display_board(board: list[list[str]]) -> None:
    """
    Виводить ігрове поле у зручному для перегляду форматі.

    :param board: Ігрове поле для відображення.
    :return: None
    """
    for row in board:
        print(f"{row[0]}  | {row[1]} | {row[2]}")
        print("---+---+---")


def make_move(board: list[list[str]]) -> None:
    """
    Запитує у гравця координати клітинки та символ (X або O).

    Перевіряє правильність введених координат, доступність клітинки
    та допустимість символу. Записує символ у вибрану клітинку.

    :param board: Ігрове поле, у яке записується символ гравця.
    :return: None
    """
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
            symbol = input("Поставте ваш символ (X or O): ").upper()

            if symbol != "X" and symbol != "O":
                print("Ви ввели неправильний символ")

            else:
                board[row][column] = symbol
                break


def is_board_full(board: list[list[str]]) -> bool:
    """
    Перевіряє, чи заповнені всі клітинки ігрового поля.

    :param board: Ігрове поле для перевірки.
    :return: True, якщо всі клітинки заповнені, інакше False.
    """
    for row in board:
        for symbol in row:
            if symbol == " ":
                return False

    return True


def check_winner(board: list[list[str]]) -> str:
    """
    Перевіряє, чи є переможець у грі.

    Перевіряє всі рядки, стовпці та діагоналі.

    :param board: Ігрове поле для перевірки переможця.
    :return: Символ переможця (X або O), якщо його знайдено,
            або порожній рядок, якщо переможця немає.
    """
    for row in board:
        if row[0] != " " and row[0] == row[1] and row[1] == row[2]:
            print("Ви перемогли!")

            return row[0]

    for column in range(3):
        if (
            board[0][column] != " "
            and board[0][column] == board[1][column]
            and board[1][column] == board[2][column]
        ):
            print("Ви перемогли!")

            return board[0][column]

    if board[0][0] != " " and board[0][0] == board[1][1] and board[1][1] == board[2][2]:
        print("Ви перемогли!")

        return board[0][0]

    elif (
        board[0][2] != " " and board[0][2] == board[1][1] and board[1][1] == board[2][0]
    ):
        print("Ви перемогли!")

        return board[0][2]

    return ""  # якщо ніхто не переміг


def main() -> None:
    """
    Запускає основний ігровий цикл.

    Створює ігрове поле, організовує ходи гравців,
    перевіряє умови перемоги та нічиєї.

    :return: None
    """
    board = create_board()

    while True:
        print()
        display_board(board)

        make_move(board)

        winner = check_winner(board)
        if winner != "":
            print(f"Символ переможця -- {winner}")
            break

        else:
            full_board = is_board_full(board)
            if full_board:
                print("Поле заповнене!")
                print("Нічия")

                break

            else:
                continue


main()
