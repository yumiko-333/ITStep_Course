import os

os.system("cls")

# Завдання 1
#
#  Ви з другом йдете до магазину за покупками. Кожен із
# вас має власний список товарів, які потрібно придбати.
#
# Деякі товари можуть повторюватися в обох списках.

#   Посилання на списки товарів. На їх основі створіть
#   нові списки:

#   ● Усі товари з обох списків (об'єднайте списки).
#   ● Усі товари з обох списків, але без повторень.
#   ● Товари, які є в обох списках.
#   ● Товари, які є у вашому списку, але відсутні у списку
#     друга.

my_list = ["хліб", "молоко", "яйця", "сир", "яблука"]
friend_list = ["молоко", "банани", "яйця", "сік", "печиво"]

print(f"Мій список -- {my_list}")
print(f"Список друга -- {friend_list}")

collective_list = my_list + friend_list
print(f"\nОб'єднаний список (наш) -- {collective_list} ")

print("\nУсі товари, але без повторень ")
unique_list = []

for product in collective_list:
    if product not in unique_list:
        unique_list.append(product)

print(unique_list)

print("\nТовари, які є в обох списках")
common_items = []

for product in collective_list:
    if product in my_list and product in friend_list:
        common_items.append(product)

print(common_items)

print("\nТовари, які є у вашому списку, але відсутні у списку друга.")
my_unique_items = []

for product in collective_list:
    if product in my_list and product not in friend_list:
        my_unique_items.append(product)

print(my_unique_items)

# -----------------------------------------------------------------------------------------------
