import os

os.system("cls")

# Завдання 1
#
#  Напишіть функцію яка виводить на екран цитати(на
# трьох рядках з лапками)
#
# “Don't let the noise of others' opinions
# drown out your own inner voice.”
# Steve Job
#
# Використовуючи цю функцію виведіть цитати 3 рази

# def quote():
#     print("“Don't let the noise of others' opinions drown out your own inner voice.”")
#     print("Steve Jobs")
#     print()

# quote()
# quote()
# quote()

# --------------------------------------------------------------------------------------

# Завдання 2
#
#  Напишіть функцію, яка розраховує вартість доставки
# Параметри: вартість замовлення
# Логіка:
#
# ● якщо вартість замовлення більше 1000 грн –
# доставка безкоштовна
# ● якщо менше – доставка 80 грн
# Результат: число, вартість доставки
#
# Розставте рядки коду у правильному порядку

# # блок 1
# if order_price >= 1000:
#     result = 0
#
# # блок 2
# return result
#
# # блок 3
# delivery = calculate_delivery(1500)
# print(delivery)
#
# # блок 4
# def calculate_delivery(order_price):
#
# # блок 5
# else:
#     result = 80

# ПРАВИЛЬНА РОЗСТАНОВКА \/\/\/

# def calculate_delivery(order_price):
#     if order_price >= 1000:
#         result = 0

#     else:
#         result = 80

#     return result

# delivery = calculate_delivery(1500)
# print(delivery)

# ----------------------------------------------------------------------------

# Завдання 3
#
#  Напишіть функцію, яка просить користувача ввести
# додатнє число(вік, вартість тощо). Якщо користувач
# вводить від’ємне число, то продовжувати запитувати
#
# Параметри: текст підказки(можете використати його у
# функції input)
#
# Результат: число, додатнє число, яке ввів користувач
#
# Є код, який використовує цю функцію, використайте
# його для перевірки

# def get_number(prompt):
#     while True:
#         number = int(input(prompt))

#         if number <= 0:
#             print("Неправильне число!")
#             continue
#         else:
#             break

#     return number

# age = get_number("Введіть ваш вік: ")
# print("Ваш вік:", age)

# ----------------------------------------------------------------------------

# Завдання 4
#
# Використовуючи функції з завдання 2 та завдання 3,
# напишіть таку програму
#
# Користувач вводить вартість замовлення(якщо число
# від’ємне, то запитати ще раз)
#
# Виведіть ціну доставки та загальну ціну до сплати

# def calculate_delivery():
#     while True:
#         order_price = int(input("Введіть ціну замовлення: "))

#         if order_price < 0:
#             print("Неправильне число")
#             continue

#         if order_price >= 1000:
#             result = 0
#             break

#         else:
#             result = 80
#             break

#     return order_price, result

# order_price, delivery = calculate_delivery()
# total = order_price + delivery

# print(f"Загальна вартість -- {total} \nЦіна доставки -- {delivery}")

# ----------------------------------------------------------------------------------------------

# Завдання 5
#
# Напишіть функцію, яка відображає горизонтальну або
# вертикальну лінію.
#
# Параметри:
# ● int - довжина лінії
# ● str - символ для заповнення
# ● bool - логічна змінна(назвіть її is_horizontal) чи
# робити лінію горизонтальною


# def make_line(length, symbol, is_horizontal):
#     if not is_horizontal:
#         for _ in range(length):
#             print(symbol)

#     else:
#         print(symbol * length)

# number = int(input("Скільки символів: "))
# symbol = input("Який символ: ")
# is_horizontal = input("Горизонтально чи вертикально: ")

# if is_horizontal.lower() == "горизонтально":
#     is_horizontal = True
# elif is_horizontal.lower() == "вертикально":
#     is_horizontal = False

# make_line(number, symbol, is_horizontal)

# -----------------------------------------------------------------------------

# Завдання 6
#
#  У кінотеатрі діє акція, при купівлі від 4 квитків
# знижка 10%
#
#  У кінотеатрі також є 2 види квитків:
# ● звичайний – 150 грн
# ● VIP – 250 грн
#
# Напишіть функцію яка повертає вартість замовлення
#
# Параметри:
# ● int – кількість квитків
# ● str – тип квитків(звичайний або VIP)
#
# Результат: float, вартість покупки
#
# З допомогою цієї функції(та можливо функцій з
# попередніх завдань) напишіть програму
#
# Програма має такі опції
# 1. показати ціни на квитки
# 2. купити квитки
# 3. вихід
#
# Користувач обирає варіант з меню поки не натисне
# вихід
#
# За потреби можете написати додаткові функції


def buy_tickets(amount, ticket_type):
    if ticket_type == "VIP":
        ticket_price = 250

    elif ticket_type == "звичайний":
        ticket_price = 150

    else:
        print("Невідомий тип квитка")
        return 0

    total = ticket_price * amount

    if amount >= 4:
        print("Зараховано знижку!")
        total -= total * (10 / 100)

    elif amount <= 0:
        print("Неправильна кількість!")
        return 0

    return total


while True:
    print("\n1. показати ціни на квитки \n2. купити квитки \n3. вихід")
    choise = int(input("Виберіть опцію: "))

    if choise == 3:
        print("До побачення!")
        break

    if choise == 1:
        print("ЦІНИ")
        print("звичайний - 150 грн \nVIP -- 250 грн")

    if choise == 2:
        ticket_type = input("\nЯкий тип квитків бажаєте? --")
        amount = int(input("Скільки квитків? --"))

        total = buy_tickets(amount, ticket_type)
        break

print(f"\nЦе коштуватиме -- {total}")

# ---------------------------------------------------------------------------------------
