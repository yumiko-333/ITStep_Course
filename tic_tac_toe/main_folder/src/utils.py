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
