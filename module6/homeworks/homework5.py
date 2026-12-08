import os
import random

os.system("cls")

# Завдання 1
#
#  Напишіть гру «Wordy». Є загадане комп’ютером
# слово з 5-ти літер, здача користувача вгадати його.
# Користувач по черзі вводить свої варіанти відповіді
# після чого показується статистика:
#
# ● скільки літер правильні і стоять в правильному
# місці
# ● скільки літер правильні, але стоять в
# неправильному місці
#
# Гра продовжується поки користувач не вгадає слово,
# або не введе END(в цьому випадку показати загадане
# слово.

# список з варіантами слів
words = [
    "кавун",
    "слива",
    "лимон",
    "книга",
    "ручка",
    "екран",
]

# вибір випадково слова зі списку
secret_word = random.choice(words)

trials = 6

while True:
    correct_letters = []
    another_place_letters = []

    if trials <= 0:
        print(f"Спроби закінчились.. Загаданим словом було {secret_word}")
        break

    print(f"\nВ вас залишилось -- {trials} спроб")

    user_word = input("\nВведіть ваше слово (5 літер): ")

    # нормалізація
    user_word = user_word.lower()

    # перевірки для завершення програми
    if user_word.upper() == "END":
        print(f"\nЗагадане слово було -- {secret_word}")
        break

    if user_word == secret_word:
        print("Ви вгадали!")
        break

    # перевірка написання
    if not user_word.isalpha():
        print("Мають бути лише літери!")
        continue

    if len(user_word) != 5:
        print("Літер має бути 5!")
        continue

    trials -= 1

    # перевірка літер на правиьних та не правильних місцях
    for i in range(len(secret_word)):
        if user_word[i] == secret_word[i]:
            correct_letters.append(user_word[i])

        elif user_word[i] in secret_word:
            another_place_letters.append(user_word[i])

    print(f"Правильних літер на своїх місцях: {len(correct_letters)}")
    print(f"Правильних літер але не на своїх місцях: {len(another_place_letters)}")

# ------------------------------------------------------------------------------------------------------
