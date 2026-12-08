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


def make_line(length, symbol, is_horizontal):
    if not is_horizontal:
        for _ in range(length):
            print(symbol)

    else:
        print(symbol * length)
