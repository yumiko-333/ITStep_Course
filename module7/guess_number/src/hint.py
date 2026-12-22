import module7.guess_number.src.config as config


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
        print(config.SMALLER)
        return False

    elif user_number < traget_number:
        print(config.HIGHER)
        return False

    else:
        return True
