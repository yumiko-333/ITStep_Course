import os
import random

import module7.guess_number.src.config as config
from module7.guess_number.src.hint import give_hint

os.system("cls")

# ВГАДАЙ ЧИСЛО


def get_target_number() -> int:
    """
    Generate the random number from 1 to 100
    which the user should guess

    :return: -- the generated number
    """
    num = random.randint(config.LOWER_NUM, config.UPPER_NUM)
    return num


def get_user_number() -> int:
    """
    Asks user to enter the number,
    If user enters not the number -- says
    that user entered not the number

    :return: -- the number written by user
    """
    while True:
        num = input("Enter your number: ")

        if not num.isdigit():
            print("You wrote not the number ")
            continue

        return int(num)


def main() -> None:
    """
    The main function which runs the game -- "Guess the Word"

    * Generates the word
    * Asks user his guesses and gives hints

    :return: None
    """
    target_num = get_target_number()

    while True:
        user_num = get_user_number()

        is_win = give_hint(target_num, user_num)

        if is_win:
            print("You have guessed")
            break


if __name__ == "__main__":
    main()
