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

colors = ["black", "yellow", "blue"]

print("Виведення кольорів")

for color in colors:
    print(color)

print("\nВиведення кольорів, які починаються на b")

for color in colors:
    if color[0] == "b":
        print(color)

print("\nБільше 5 літер")

for color in colors:
    if len(color) >= 5:
        print(color)

print("\nДодаються red, green, purple")

colors.append("green")
colors.append("red")
colors.append("purple")

print(colors)

print("\nВидалення blue")

for color in colors:
    if color == "blue":
        colors.remove(color)

        print(colors)

print("\nВсі слова у списку -- upper")

for i in range(len(colors)):
    colors[i] = colors[i].upper()

print(colors)
