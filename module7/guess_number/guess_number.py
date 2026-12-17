import os
import random

os.system("cls")

# ВГАДАЙ ЧИСЛО


def get_target_number() -> int:
    """
    Generate the random number from 1 to 100
    which the user should guess

    :return: -- the generated number
    """
    num = random.randint(1, 100)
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


def give_hint(traget_number: int, user_number: int) -> bool:
    """
    Compares the number from user with the number generated
    by computer and says some hint (more or less)

    also returns the result if the user guessed

    :param target_number: int -- the number from computer

    :param user_number: int -- the number from user

    :return:
        bool -- True or False, checks if the user guessed the word
    """
    if user_number > traget_number:
        print("Less")
        return False

    elif user_number < traget_number:
        print("More")
        return False

    else:
        return True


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


main()
