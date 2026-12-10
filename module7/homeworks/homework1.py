import os

os.system("cls")

# Завдання 1
#
# Напишіть функцію, яка відображає наступний текст
# “Don't compare yourself with anyone in this world…
# if you do so, you are insulting yourself.”
# Bill Gates

# def say_phrase():
#     print(" “Don't compare yourself with anyone in this world… if you do so, you are insulting yourself.” ")
#     print("Bill Gates")

# say_phrase()

# ---------------------------------------------------------------------------------------

# Завдання 2
#
#  Напишіть функцію, яка відображає пустий(лише межі)
# або заповнений квадрат.
#
# Параметри:
# ● int – довжина сторони
# ● str – символ для заповнення
# ● bool - логічна змінна(назвіть її is_full) чи квадрат має
#   бути заповненим

# def draw_square(lenght, symbol, is_full):
#     if is_full:
#         for _ in range(lenght):
#             print(lenght * symbol)

#     else:
#         print(lenght * symbol)

#         for _ in range(lenght - 2):
#             print(symbol + (lenght - 2) * " " + symbol)

#         print(lenght * symbol)

# lenght = int(input("Введіть довжину сторони квадрата: "))
# symbol = input("Введіть символ для заповнення: ")
# is_full = input("Заповнений? : ")

# if is_full.lower() == "так":
#     is_full = True

# elif is_full.lower() == "ні":
#     is_full = False

# draw_square(lenght, symbol, is_full)

# -----------------------------------------------------------------------------

# Завдання 3
#
#  У кав’ярні подають такі напої
# ● Еспресо – 60 грн
# ● Американо – 75 грн
# ● Капучино – 90 грн
# ● Латте – 100 грн
#
# Напишіть функцію, яка повертає вартість замовлення
#
# Параметри:
# ● int – кількість чашок кави
# ● str – назва кави
#
# Результат: int, вартість замовлення
#
# Напишіть також функцію яка показує меню кав’ярні
# Використовуючи ці функції напишіть програму з таким
# функціоналом
#
# 1. показати меню
# 2. замовити каву
# 3. вихід

ESPRESSO_PRICE = 60
AMERIKANO_PRICE = 75
CAPPUCINNO_PRICE = 90
LATTE_PRICE = 100


def order_coffee(coffee_amount, coffee_type):
    if coffee_amount <= 0:
        print("Неправильна кількість!")
        return 0

    if coffee_type.lower() == "еспресо":
        total = coffee_amount * ESPRESSO_PRICE
        print(f"Ваше замовлення коштуватиме -- {total} грн")

    elif coffee_type.lower() == "американо":
        total = coffee_amount * AMERIKANO_PRICE
        print(f"Ваше замовлення коштуватиме -- {total} грн")

    elif coffee_type.lower() == "капучино":
        total = coffee_amount * CAPPUCINNO_PRICE
        print(f"Ваше замовлення коштуватиме -- {total} грн")

    elif coffee_type.lower() == "латте":
        total = coffee_amount * LATTE_PRICE
        print(f"Ваше замовлення коштуватиме -- {total} грн")

    else:
        print("Неправильний напій")
        return 0

    return total


while True:
    print("\n1. показати меню \n2. замовити каву \n3. вихід")
    option = int(input("Виберіть функцію: "))

    if option == 3:
        print("До побачення!")
        break

    elif option == 1:
        print("МЕНЮ")
        print(
            "\n● Еспресо – 60 грн \n● Американо – 75 грн \n● Капучино – 90 грн \n● Латте – 100 грн"
        )

    elif option == 2:
        coffee_amount = int(input("Скільки чашок кави кави ви бажаєте: "))
        coffee_type = input("Яку каву бажаєте: ")

        order_coffee(coffee_amount, coffee_type)

    else:
        print("Неправильна опція")
