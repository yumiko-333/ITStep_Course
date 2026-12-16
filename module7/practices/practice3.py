import os

os.system("cls")

# Завдання 1
#
#  Напишіть функцію, яка формує короткий опис товару
# для інтернет-магазину.
#
# Параметри:
# ● str – назва товару
# ● float – ціна товару
# ● str – валюта, за замовчуванням грн
# ● bool – чи є в наявності, за замовчуванням True

# def describe_product(name: str, price: float, currency: str ="грн", available: bool =True) -> None:
#     print(f"Товар: {name}")
#     print(f"Ціна: {price} {currency}")

#     if available:
#         print("Наявність: є в наявності")
#     else:
#         print("Наявність: немає в наявності")

# ## ноутбук 25_000 грн, є в наявності
# describe_product("ноутбук", 25_000, "грн", True)
# print()
# # використати значення за замовчуванням
# describe_product("ноутбук", 25_000)
# print()
# # вказати валюту та наявність товару явно як параметри функції(позиційні параметри)
# describe_product("ноутбук", 25_000, "грн", True)
# print()
# # вказати всі 4 параметри функції як іменні в довільному порядку
# describe_product(name="ноутбук", currency="грн", available=True, price=25_000)
# print()

# ## лампа 21.50 usd немає в наявності
# describe_product("лампа", 21.50, "usd", False)
# print()
# # вказати валюту та наявність товару явно як параметри функції(позиційні параметри)
# describe_product("лампа", 21.50, "usd", False)
# print()
# # вказати всі 4 параметри функції як іменні в довільному порядку
# describe_product(price=21.50, name="лампа", available=False, currency="usd")

# ------------------------------------------------------------------------------------------------------

# Завдання 2
#
#  Напишіть функцію для оформлення замовлення в
# кав'ярні.
#
# Параметри:
# ● str – назва напою
# ● str – розмір, один з малий, середній великий
# ● str – вид молока(звичайне, вівсяне, мигдальне) або
# без молока, за замовчуванням без молока
# ● int – кількість ложок цукру, якщо 0 то пишіть без
# цукру, інакше {num} ложок цукру
# ● bool – з собою чи в закладі, за замовчуванням False

# coffee = ["капучино", "лате", "какао", "раф"]
# sizes = ["маленький", "середній", "великий"]
# milk_types = ["звичайне", "вівсяне", "мигдальне"]


# def order_coffee(
#     name: str, size: str, milk_type: str, sugar: int, is_takeaway: bool = False) -> None:
#     if name in coffee:
#         print(name)
#     else:
#         print("Такої кави у нас немає")
#         return None

#     if size in sizes:
#         print(f"\t{size} розмір")
#     else:
#         print("\tТакого розміру у нас немає")
#         return None

#     if milk_type in milk_types:
#         print(f"\t{milk_type} молоко")

#     elif milk_type == "без молока":
#         print("\tбез молока")

#     else:
#         print("\tТакого молока у нас немає")
#         return None

#     if sugar == 0:
#         print("\tБез цукру")

#     elif sugar > 0:
#         print(f"\t{sugar} ложок цукру")

#     if is_takeaway:
#         print("\tЗ собою")
#     else:
#         print("\tВ закладі")

# while True:
#     coffee_name = input("Яку каву бажаєте? -- ").lower()
#     size = input("Якого розміру? -- ").lower()

#     milk_type = input("Яке молоко? -- ").lower()
#     sugar = int(input("Скілбки ложок цукру? -- "))

#     is_takeaway = input("В закладі чи з собою? -- ").lower()
#     if is_takeaway == "в закладі":
#         is_takeaway = False

#     elif is_takeaway == "З собою":
#         is_takeaway = True

#     break

# order_coffee(coffee_name, size, milk_type, sugar, is_takeaway)

# -----------------------------------------------------------------------------------------------

# Завдання 3
#
#  Напишіть функцію, яка повертає список речей для
# подорожі.
#
# Параметри:
# ● int – кількість днів
# ● str – пора року, за замовчуванням літо
# ● list – список необхідних речей, за замовчуванням
# паспорт, зарядка, гроші
# ● list – список додаткових речей, за замовчуванням
# порожній список
#
#  Результат: список з усіма необхідними речами
#
# Логіка:
# ● мають бути усі необхідні речі
# ● якщо надворі літо, взяти сонцезахисний крем та
# окуляри
# ● якщо надворі зима, взяти шапку та рукавиці
# ● якщо надворі осінь, взяти дощовик
# ● якщо поїздка більше ніж на тиждень, взяти
# додатковий одяг
# ● якщо ще немає, додати додаткові речі
#
# Відтестуйте цю функцію з різними наборами
# параметрів та переконайтесь що вона не змінює списки
# які ви передаєте як параметри


def get_travel_items(
    days: int,
    season: str = "Літо",
    essential_items: list[str] = None,
    additional_items: list[str] = None,
) -> list[str]:
    items = additional_items[:]
    essential = essential_items[:]

    if season == "Літо":
        items.append("сонцезахисний крем")
        items.append("окуляри")

    elif season == "Зима":
        items.append("шапка")
        items.append("рукавички")

    elif season == "Осінь":
        items.append("дощовик")

    if days >= 7:
        essential.append("додатковий одяг")

    if not additional_items:
        items.append("додаткові речі")

    return essential_items + additional_items


new_essential = ["паспорт", "телефон"]
new_additional = ["книга", "навушники"]

original_essential = new_essential[:]
original_additional = new_additional[:]

result = get_travel_items(5, "Зима", new_essential, new_additional)

print(result)

# перевірки
print(new_essential == original_essential)
print(new_additional == original_additional)

# якщо 2 True -- перевірки пройдені, все правильно
