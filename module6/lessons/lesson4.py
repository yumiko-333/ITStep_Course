import os

os.system("cls")

# змінювальні / незмінювальні типи даних


# видалення елементів у циклі

# items = ["молоко", "сир", "червона ікра", "хліб", "чай"]

# # видалити товари, які меньші за 6 літер

# for item in items:
#     if len(item) < 6:
#         items.remove(item)

# print(items)

# # правильний спосіб -- створити новий список

# long_items = []

# for item in items:
#     if len(item) >= 6:
#         long_items.append(item)

# списки з рядками \/\/\/

# підказка вс коду
# : list[тип данних]


# words: list[str] = ["кіт", "собака", "миша", "кроль"]

# # перевести всі елементи у верхній регістр

# for i in range(len(words)):
#     words[i] = words[i].upper()

# print(words)

# виведення товарів через кому

# items = input("Введіть назви товарів через кому: ")

# print(items)

# items = items.split(", ")

# print(items)

# сортування

# nums = [10, 2, 5, 1]

# nums.sort(reverse=True)

# print(nums)

# items = ["молоко", "сир", "червона ікра", "хліб", "чай"]

# items.sort()

# print(items)

months = ["Jun", "Feb", "Jul", "Nov", "Oct", "Dec", "May", "Mar", "Apr"]

salaries = [800, 900, 950, 1000, 1200, 1300, 1500, 1700, 2000]

month = input("Введіть назву місяця: ")

index = months.index(month)

salary = salaries[index]

print(f"Плата за місяць {month} склала {salary} $")
