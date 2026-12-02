import os

os.system("cls")

# Завдання 1
#
#  Створіть список кольорів [“black”, “yellow”, “blue”]
#
# ● Виведіть усі кольори(через цикл)
# ● Виведіть кольори які починаються на b
# ● Виведіть кольори де більше 5-ти літер
# ● Добавте кольори red, green, purple
# ● Зробіть усі слова в списку upper
# ● Видаліть blue
# ● Відсортуйте список в алфавітному порядку
# ● У списку що вийшов виведіть елементи у форматі:
#   ○ 1. колір
#   ○ 2. колір

# colors = ["black", "yellow", "blue"]

# print("Виведення кольорів")

# for color in colors:
#     print(color)

# print("\nВиведення кольорів, які починаються на b")

# for color in colors:
#     if color[0] == "b":
#         print(color)

# print("\nБільше 5 літер")

# for color in colors:
#     if len(color) >= 5:
#         print(color)

# print("\nДодаються red, green, purple")

# colors.append("green")
# colors.append("red")
# colors.append("purple")

# print(colors)

# print("\nВидалення blue")

# for color in colors:
#     if color == "blue":
#         colors.remove(color)

#         print(colors)

# print("\nВсі слова у списку -- upper")

# for i in range(len(colors)):
#     colors[i] = colors[i].upper()

# print(colors)

# print("\nСортування в алфавітному порядку")

# colors.sort()
# print(colors)

# print("\nВивід в іншому форматі")

# for i in range(len(colors)):
#         print(f"{i + 1}. {colors[i]}")

# ------------------------------------------------------------------------

# Завдання 2
#
# Користувач вводить слова через пропуск. Потрібно до
# кожного слова добавити ** на початку та в кінці і вивести
# результат через кому

# words_list = []

# words = input("Введіть слова через пропуск: ")
# words = words.split()

# for word in words:
#     word = "**" + word + "**"

#     words_list.append(word)

# print(words_list)

# ----------------------------------------------------------------------

# Завдання 3
#
# Є два списки:
#   ● товари – ["хліб", "молоко", "сир", "яблука", "кава"]
#   ● ціни – [20.5, 28.0, 120.0, 45.3, 89.9]
#
# Користувач вводить назву товару, якщо такого товару
# немає, повідомити про це.
#
# Якщо товари є, то отримати його індекс та вивести
# відповідну ціну.

# Виправіть помилку в коді

# products = ["хліб", "молоко", "сир", "яблука", "кава"]
# prices = [20.5, 28.0, 120.0, 45.3, 89.9]

# product = input("Введіть назву товару: ")

# if product == products:     # помилка 1, тут неправильна перевірка, має бути product in products
#     price = prices[product]     # помилка 2, тут потрібно знайти індекс товару у списку товарів що бдазнатися його ціну зі списку цін
#     print(f"Ціна товару {product}: {price} грн")
# else:
#     print("Такого товару немає в списку.")

# ПРАВИЛЬНИЙ ВАРІАНТ КОДУ \/\/\/

# products = ["хліб", "молоко", "сир", "яблука", "кава"]
# prices = [20.5, 28.0, 120.0, 45.3, 89.9]

# product = input("Введіть назву товару: ")

# if product in products:
#     index = products.index(product)
#     price = prices[index]

#     print(f"Ціна товару {product}: {price} грн")
# else:
#     print("Такого товару немає в списку.")

# ----------------------------------------------------------------------------------

# Завдання 4
#
# На основі попереднього завдання створіть консольну
# програму магазину.
#
#   Функціонал:
#
#   ● додати товар до кошика
#   ● видалити товар з кошика
#   ● вивести загальну ціну
#   ● очистити кошик
#   ● добавити новий товар у магазин
#   ● вихід
#
# Для цього створіть список counts де зберігатимуться
# кількості відповідних товарів у кошику

products = ["хліб", "молоко", "сир", "яблука", "кава"]
prices = [20.5, 28.0, 120.0, 45.3, 89.9]

counts = []
total = 0

while True:
    product = input("Введіть назву товару: ")

    if product in products:
        index = products.index(product)
        price = prices[index]

        print(f"Ціна товару {product}: {price} грн")

        print("\nМеню \\/\\/\\/ ")
        print(
            "1. додати товар до кошика \n2. видалити товар з кошика \n3. вивести загальну ціну \
          \n4. очистити кошик \n5. добавити новий товар у магазин  \n6. вихід"
        )

        option = int(input("\nВиберіть опцію з Меню: "))

        if option == 6:
            print("Вихід")
            break

        if option == 1:
            counts.append(product)
            total += price

            print("Товар додано!")

        elif option == 2:
            if product in counts:
                counts.remove(product)
                total -= price

                print("Товар видалено!")
            else:
                print("Товару нема у кошику.")

        elif option == 3:
            counts.append(product)
            total += price

            print(f"Загальна ціна: {total}")

        elif option == 4:
            counts = []
            total = 0

        elif option == 5:
            new_product = input("Введіть назву нового товару: ")
            new_price = float(input("Введіть ціну новго товару: "))

            product.append(new_product)
            prices.append(new_price)

    else:
        print("Такого товару немає в списку.")

    # знаю тут э проблеми у розсташуванні запитань у циклі, наразі просто не маю часу замінити все та зробити все правильно
