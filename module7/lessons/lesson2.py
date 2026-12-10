import os

os.system("cls")

#  ----------------------------------------
# def add(a, b):
#     result = a + b      # локальна змінна

#     return result

# total = add(3, 2)
# print(total)

# result = 10     # глобальна змінна
# print(f"{result = }")

# ----------------------------------------

# def calculate():
#     secret = 42
#     return secret * 2

# total = calculate()
# print(total)

# ----------------------------------------

# вказати типи даних та результатів

# def devide(a:int, b:int) -> float:
#     result = a / b

#     return result

# def add(a:int, b:int) -> int:
#     result = a + b

#     return result


# result = devide(11, 7)
# print(f"{result:.2f}")

# total = add("hello, ", "world") # its okay ;)
# print(total)

# --------------------------------------

# list[str] -- список з рядками
# def show_lenght(items:list[str]) -> None:
#     lenght = len(items)

#     # додати новий пристрій
#     items.append("phone")

#     print(f"Кількість елементів -- {lenght}")

# products = ["TV", "Computer"]
# show_lenght(products)

# print(f"{products = }")

# -----------------------------------------

# def change_num(num: int) -> int:
#     num += 1

# res = 10
# change_num(res)
# print(res)

# ------------------------------------------

# список оцінок


# додати оцінку
def add_grade(grades: list[int]) -> None:
    grade = int(input("Додати оцінку -- "))

    grades.append(grade)


# видалити оцінку
def delete_grade(grades: list[int]) -> None:
    grades.pop(0)


# знайти середню
def get_average(grades: list[int]) -> float:
    total = sum(grades)
    count = len(grades)

    return total / count


grades = [11, 11, 10, 10, 8]

add_grade(grades)
print(grades)

delete_grade(grades)
print(grades)

get_average(grades)
print(f"Середня оцінка -- {get_average(grades)}")
