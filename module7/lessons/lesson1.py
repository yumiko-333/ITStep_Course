import os

os.system("cls")

# функції

# оголошення функції
# def ім'я_функції():
#   код функції

# def greeting():
#     print("Hello")
#     print("How are u?")


# # виклик фунції
# greeting()

# -----------------------------------

# параметри функії

# def greeting(name):
#     print(f"Hello {name}")
#     print("How are u?")

# name = "John"
# greeting(name)

# greeting("Mary")

# user = "Client"
# greeting(user)

# ---------------------------------

# функція для обрахунку

# def add(num1, num2):
#     result = num1 + num2

#     print(f"{num1 =}")
#     print(f"{num2 =}")
#     print(f"Сума = {result}")
#     print()

# add(1, 10)

# total = 10
# bonus = 88
# add(total, bonus)

# ----------------------------------

# def greeting(name, age):
#     print(f"Hello {name}")
#     print(f"{age} years")

# greeting("John", 46)

# name = "Mary"
# age = 12
# greeting(name, age)

# -----------------------------------

# результат функції

# def add(num1, num2):
#     result = num1 + num2

#     return result

# # змінна = ім'я_функції(параметри)
# result = add(2, 98)
# print(result)

# total = add(7, 45)
# print(total)

# -------------------------------------

# функції яка запитує ім'я

# def get_name():
#     while True:
#         name = input("Введіть ваше ім'я: ")

#         # перевірки
#         if not name.isalpha():
#             print("Мають бути лише літери")
#             continue

#         if len(name) <= 0:
#             print("Ім'я не може бути порожнім")
#             continue

#         break

#     return name

# def greeting(name, age):
#     print(f"Hello {name}")
#     print(f"{age} years")

# age = int(input("Введіть свій вік: "))
# name = get_name()

# greeting(name, age)

# ---------------------------------------------------


def add(num1, num2, show):
    if show:
        print(f"{num1 =}")
        print(f"{num2 =}")

    result = num1 + num2
    return result


total = add(2, 8, False)
print(total)

result = add(12, 8, True)
print(result)
