import os
import random

os.system("cls")

# Завдання 1
#
#  Напишіть функцію яка виводить на екран елементи
# списку, кожен на окремому рядку та з невеликим
# відступом(4 пробіли). Перед елементами списку треба ще
# вивести певну фразу
#
# Якщо список порожній, то просто вивести фразу:
#   Список порожній
#
#       Параметри:
#       ● list – сам список
#       ● str – фраза на початку

# def show_list(items: list[str], heading: str) -> None:
#     for _ in range(len(items)):
#         print(f"{heading} {_ + 1} - {items[_]}")

#     if not items:
#         print("Список порожній!")


# products = ["Молоко", "Хліб", "Яйця", "Сир"]
# show_list(products, "Вміст кошика")

# ------------------------------------------------------------

# Завдання 2
#
#  Напишіть функцію, яка пвертає список тих імен, які
# починаються на певну літеру
#
# Параметри:
# ● list – список всіх імен
# ● str – літера, може бути малою
#
# Результат: list – список імен, які починаються на
# потрібну літеру
#
# Виправіть помилку в коді \/\/\/

# def find_names(names, letter):
#     correct_names = []
#
#     for name in range(len(names)):        # помилка у тому що перевіряються індекси а не імена має бути просто names а не range(len(names))
#         if name[1] = letter:      # перевіряється не той індекс, в пайтоні перший символ це 0 індекс
#             correct_names.append(letter)  # додається літера а має додаватись ім'я
#
#     return names      # був створений спецыальний список, маэ повертатися саме він
#
#
# names = ["Анна", "Андрій", "Олег", "Олександр", "Марія", "Артем"]
# filtered_names = find_names("а", names)
#
# print(filtered_names)

# правильний варіант коду \/\/\/
# def find_names(names: list[str], letter: str) -> list[str]:
#     correct_names = []

#     for name in names:
#         if name[0].lower() == letter:
#             correct_names.append(name)

#     return correct_names


# names = ["Анна", "Андрій", "Олег", "Олександр", "Марія", "Артем"]
# filtered_names = find_names(names, "а")

# print(filtered_names)

# -----------------------------------------------------------------------------

# Завдання 3
#
#  Напишіть функцію яка видаляє певний елемент зі
# списку.
#
# Параметри:
# ● list – список елементів
# ● str – елемент для видалення
#
# Функція нічого не повертає, список повинен
# змінитися за межами функції

# def remove_element(elements: list[str], element: str) -> None:
#     elements.remove(element)

# elements = ["hello", "world", "!"]
# element = "world"
# remove_element(elements, element)

# print(elements)

# -------------------------------------------------------------------------------

# Завдання 4
#
# Напишіть програму для плейлисту
#
# Функціонал:
# 1. показати плейлист
# 2. додати пісню(в кінець списку)
# 3. видалити пісню за назвою
# 4. знайти пісню за частиною назви
# 5. перемішати плейлист
# 6. вихід
#
# Для кожного пункту(окрім виходу) напишіть
# відповідну функцію.
#
# Також додатково напишіть допоміжні функції
# ● показати опції
# ● показати плейлист(фактично вже написана в
# завданні 1)
# ● отримати назву пісні від користувача,
#
#   Додаткові вимоги
# ● регістр назви пісні немає значення, можете
# зберігати все малими літерами
#    ● якщо треба показати порожній плейлист, то
#      виведіть повідомлення що плейлист порожній
#       ● якщо користувач хоче додати пісню яка вже є в
#         плейлисту, то не додавати а вивести відповідне
#         повідомлення
#           ● якщо користувач хоче видалити пісню якої
#             немає в плейлисту, то вивести повідомлення
#             про це


def show_options() -> None:
    print(
        "\n1. показати плейлист \n2. додати пісню(в кінець списку) \n3. видалити пісню за назвою \
          \n4. знайти пісню за частиною назви \n5. перемішати плейлист \n6. вихід \n7. показати в алфавітному порядку"
    )


def show_playlist(playlist: list[str]) -> None:
    if not playlist:
        print("Ваш плейлист порожній!")
    else:
        print(f"Ваш плейлист: \n{playlist}")


def get_song() -> str:
    song = input("Введіть назву пісні -- ").lower()

    return song


def add_song(playlist: list[str], song: str) -> None:
    if song in playlist:
        print("Пісня вже у плейлисті")
    else:
        playlist.append(song)


def remove_song(playlist: list[str], song: str) -> None:
    if song not in playlist:
        print("Такої пісні у плейлисті немає")
    else:
        playlist.remove(song)


def find_songs(playlist: list[str], part: str) -> None:
    for song in playlist:
        if part in song:
            print(f"Пісню знайдено! Назва -- {song}")


def shuffle_playlist(playlist: list[str]) -> None:
    if playlist:
        random.shuffle(playlist)
        print("Плейлист перемішано")
        print(playlist)
    else:
        print("Плейлист порожній")


# функція для завдання 5
def show_alpha_order(playlist: list[str]) -> None:
    playlist.sort()
    print(f"Пісні в алфавітному порядку -- {playlist}  ")


playlist = []

while True:
    show_options()
    choice = int(input("Оберіть опцію: "))

    if choice == 1:
        show_playlist(playlist)

    elif choice == 2:
        song = get_song()
        add_song(playlist, song)

    elif choice == 3:
        song = get_song()
        remove_song(playlist, song)

    elif choice == 4:
        part = input("Введіть частину назви пісні -- ")
        find_songs(playlist, part)

    elif choice == 5:
        shuffle_playlist(playlist)

    elif choice == 6:
        print("Програму закінчено!")
        break

    # Завдання 5
    #
    #  Додайте до попереднього завдання опцію: показати
    # плейлист в алфавітному порядку
    #
    #   Оригінальний порядок пісень в самому списку при
    # цьому не повинен змінюватись
    elif choice == 7:
        show_alpha_order(playlist)

    else:
        print("Невілома опція, спробуйте ще раз")

# -----------------------------------------------------------------------------------
