import os

os.system("cls")

# Завдання 1
#
#  Напишіть програму менеджера витрат
#
# Функціонал
# 1. показати всі витрати(лише числа)
# 2. додати нову витрату
# 3. показати найбільшу витрату
# 4. показати відсоток витрат більших за певне
# число
# 5. вихід
#
# Для кожного пункту(окрім виходу) напишіть
# відповідну функцію.
#
# Також додатково напишіть допоміжні функції
# ● показати опції
# ● отримати додатне число від користувач


def show_options() -> None:
    print("\nФункціонал")
    print("1. показати всі витрати")
    print("2. додати нову витрату")
    print("3. показати найбільшу витрату")
    print("4. показати відсоток витрат більших за певне число")
    print("5. вихід")


def get_number() -> int:
    while True:
        number = int(input("Введіть число -- "))

        if number > 0:
            return number
        else:
            print("Неправильне число, спробуйте ще раз")


def show_spending() -> None:
    if spendings:
        print("\nВаші витрати")

        for spending in spendings:
            print(spending)

    else:
        print("В вас немає витрат")


def add_spending() -> None:
    spending = get_number()
    spendings.append(spending)


def show_max_spending() -> None:
    if spendings:
        print("\nНайбільша витрата ")
        print(max(spendings))

    else:
        print("В вас немає витрат")


def show_percent() -> float:
    count = 0
    number = get_number()

    if spendings:
        for spending in spendings:
            if number < spending:
                count += 1

        percent = (count / len(spendings)) * 100
        return percent

    else:
        print("Витрат немає")
        return 0


spendings = []

while True:
    show_options()
    option = int(input("Виберіть опцію -- "))

    if option == 1:
        show_spending()

    elif option == 2:
        add_spending()

    elif option == 3:
        show_max_spending()

    elif option == 4:
        percent = show_percent()
        print(f"\nВідсоток витрат більших за ваше число -- {percent:.0f}%")

    elif option == 5:
        print("Програму завершено")
        break

    else:
        print("\nТакої функції немає, спробуйте ще раз")
