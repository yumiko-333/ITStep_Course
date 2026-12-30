# Завдання 1

# Напишіть власний модуль string_utils.py з наступними
# функціями:
# ● Видалення знаків пунктуації з рядка: ,.?!;:
# ● Підрахунок кількості голосних у рядку
# ● Перевірка чи є рядок паліндромом(читається
# однаково задом наперед)

# ---------------------------------------------------------------------------

# Завдання 2

# Використовуючи модуль з попереднього завдання, в
# новому файлі напишіть таку функцію
#
#   Параметри: str – текст від користувача
#
#   Функція повинна видалити всі знаки пунктуації,
# вивести на екран кількість голосних літер та чи є текст
# паліндромом

# from src.string_utils import remove_punctuation, count_vowels, is_palidrome


# def main(text: str) -> None:
#     text = remove_punctuation(text)
#     print(f"\nВаш текст без пунктуації \n{text}")

#     count = count_vowels(text)
#     print(f"\nВ вашому тексті -- {count} голосних")

#     print()
#     is_text_palidrome = is_palidrome(text)
#     if is_text_palidrome:
#         print("Ваш текст паліндром")

#     else:
#         print("Ваш текст не паліндром")


# text = input("Введіть свій текст: ")
# main(text)

# -------------------------------------------------------------------------------

# Завдання 3
# Встановіть бібліотеку pillow
# pip install pillow
#
# Імпортуйте з нього функцію create_snowflake
#
# З її допомогою створіть 3 різних зображень
# сніжинок(самі файли з зображенням збережіть в окрему
# папку і теж добавте в пул реквест)


# create_snowflake(
#     filename="snowflake1.png",
#     style="fern",
#     radius=300,
#     line_width=10,
#     color="black",
#     background="white",
#     arms=5,
#     rotation=45,
#     padding=60,
#     seed=None,
#     scale=5
# )

# create_snowflake(
#     filename="snowflake2.png",
#     style="diamond",
#     radius=150,
#     line_width=15,
#     color="blue",
#     background="black",
#     arms=10,
#     rotation=59,
#     padding=60,
#     seed=None,
#     scale=9
# )

# create_snowflake(
#     filename="snowflake3.png",
#     style="random",
#     radius=400,
#     line_width=3,
#     color="purple",
#     background="black",
#     arms=12,
#     rotation=0,
#     padding=30,
#     seed=None,
#     scale=16
# )
