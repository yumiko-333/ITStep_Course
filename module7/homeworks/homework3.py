import os

os.system("cls")

# Завдання 1
#
# Напишіть функцію, яка отримує ім’я студента та
# виводить повідомлення:
# «You are welcome, [студент]»
# За замовчуванням, має бути ваше ім’я

# def greet_student(name: str = "Eugene") -> None:
#     print(f"You are welcome, {name}")

# name = input("Enter your name: ")
# greet_student(name)

# ----------------------------------------------------------------------

# Завдання 2
#
#  Напишіть функцію, яка отримує два числа як
# параметри та тип операції, що з ними можна зробити:
#
# ● Якщо він add, то поверніть суму чисел
# ● Якщо diff, то поверніть різницю чисел
# ● Якщо mult, то поверніть добуток чисел
# ● Якщо щось інше, виведіть інформацію про помилку
#   За замовчуванням add

# def get_numbers(num1: int, num2: int, operation_type: str = "add") -> int:
#     if operation_type == "add":
#         result = num1 + num2
#         print(f"{num1} + {num2} = {result}")

#     elif operation_type == "diff":
#         result = num1 - num2
#         print(f"{num1} - {num2} = {result}")

#     elif operation_type == "mult":
#         result = num1 * num2
#         print(f"{num1} * {num2} = {result}")

#     else:
#         print("Помилка, такої операції немає")
#         return -1

#     return result

# num1 = int(input("Введіть перше число: "))
# num2 = int(input("Введіть друге число: "))
# operation_type = input("Введіть тип операції: ")

# result = get_numbers(num1, num2, operation_type)

# ---------------------------------------------------------------------------------

# Завдання 3
#
# Напишіть функцію, яка отримує назву свята та список
# гостей(за замовчуванням порожній).
#
# Виведіть кожному гостю повідомлення:
# «[ім’я], you are invited to [назва свята]»
#
#  Якщо гостей немає, то потрібно вивести No guests


def invite_guests(holiday: str, guests: list[str] = None) -> None:
    if guests:
        for guest in guests:
            print(f"{guest}, you are invited to {holiday}")

    elif not guests:
        print("No guests...")


holiday = input("Enter the holiday name -- ")
guests = input("Enter guests names (separated by a space) -- ")

guests = guests.split()
print()  # для кращого вигляду
invite_guests(holiday, guests)
