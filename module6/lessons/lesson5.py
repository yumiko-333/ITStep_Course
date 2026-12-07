import os

os.system("cls")

# введення даних (рефакторинг коду)

# words = input("")
# words = words.split(", ")

# for word in words:

#     if word.isalpha():
#         print()

#     else:
#         for ch in word:
#             if not ch.isalpha():
#                 print()

#     print()

# --------------------------------------------------------------------------------------

# ВІСИЛЬНИЦЯ

secret_word = "wikipedia"

# змінні для роботи
used_letters = []  # список вже введених користувачем літер
hidden_letters = ["_"] * len(secret_word)

trials = 10  # кількість спроб
# гра
while True:
    # показати приховане слово (____)
    print("".join(hidden_letters))

    # перевірка чи залишились спроби
    if trials == 0:
        print("Ви використали всі спроби")
        print(f"Загадане слово це -- {secret_word}")

        break

    # питаємо літеру
    guess_letter = input("Введіть ваш варіант літери: ")

    # нормалізація
    guess_letter = guess_letter.lower()
    guess_letter = guess_letter.strip()  # позбутись лишніх пропусків

    # перевірки
    # не літера
    if not guess_letter.isalpha():
        print("Ви ввели не літеру")
        continue

    # літера має бути лише одна
    if len(guess_letter) != 1:
        print("Треба ввести одну літеру!")
        continue

    # літера була раніше
    if guess_letter in used_letters:
        print("Ця літера вже була раніше")
        continue

    used_letters.append(guess_letter)  # літера додається в використані слова

    # перевірка чи користувач вгадав літеру
    if guess_letter in secret_word:
        for i in range(len(secret_word)):
            if secret_word[i] == guess_letter:
                hidden_letters[i] = guess_letter

    else:  # кількість спроб
        trials -= 1

        print("Цієї літери немає")
        print(f"В вас залишилось {trials} спроб")

    if "_" not in hidden_letters:  # закінчення, перемога
        print("Ви перемогли!")
        break
