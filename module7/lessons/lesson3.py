import os

os.system("cls")

# def get_positive_number(prompt: str) -> int:
#     if prompt == "":
#         print("Не можна передавати порожній рядок   ")

#         return -1

#     while True:
#         num = int(input(prompt))

#         if num > 0:
#             return num

#         print("Число має бути додатнім")

# price = get_positive_number("Введіть ціну -- ")
# print(price)

# -------------------------------------------------------------------------------

# параметри за замовчуванням

# def show_weather(city: str, day: int = 15) -> None:
#     print(f"В місті {city}, {day} грудня, погода: йде сніг  ")


# show_weather("Одеса")   # day = 15
# show_weather("Одеса", 20)   # day = 20

# ------------------------------------------------------------------------------

# def show_weather(day: int, city: str = "Полтава") -> None:
#     print(f"В місті {city}, {day} грудня, погода: йде сніг  ")

# show_weather(10, "Харків")  # позиційні параметри

# show_weather(day=17, city="Херсон") # іменні параметри

# ---------------------------------------------------------------------------------

# значення за замовчуванням: списки

# списки не можуть бути значеннями за замовчуванням

# def add_note(task: str, notes: list[str] = []) -> None:
#     print(f"додано завдання {task} до списку")
#     notes.append(task)
#     print(notes)

# # tasks = ["Провести заняття", "зайнятися спортом"]
# # add_note("Піти на прогулянку", tasks)
# # print(tasks)


# ________


def add_note(task: str, notes: list[str] = None) -> None:
    # перевірка чи використовувати список notes
    if notes is None:  # is -- = для None
        notes = []

    print(f"додано завдання {task} до списку")
    notes.append(task)
    print(notes)


add_note("провести заняття")
add_note("зайнятися спортом")
