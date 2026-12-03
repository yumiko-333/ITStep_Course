import os

os.system("cls")

# Завдання 1
#
#  Є список з іменами. Видаліть лишні пробіли і
# переведіть їх у формат “Прізвище Ім’я”

# bad_names = [
#     " іванов пЕТРО",
#     "сидорЕНКО марія ",
#     " Коваленко    АНДРІЙ",
#     " мИХАЙЛЕНКО оЛЕНА   ",
# ]

# names =[]

# for name in bad_names:
#     name = name.strip()
#     name = name.title()
#     name = name.split()

#     name = (" ".join(name))

#     names.append(name)

# print(names)

# -------------------------------------------------------------------------------------------

# Завдання 2
#
# Є список який потенційно містить номери
# банківських карток. Для кожного елемента списку:
#
#   ● видаліть усі пробіли та дефіси
#
#       ● якщо рядок складається не з цифр або містить не 16
#         символів – видаліть
#
#               ● створіть новий список куди добавте замасковані
#                 номери(лишаєте лише перші та останні 4 цифри а
#                 решту замінити на *, приклад 1234********7896
#

# bad_passwords = [
#     "1234 5678 9012 3456",  # ОК
#     " 4444-3333-2222-1111",  # OK
#     "abcd efgh ijkl mnop",  # wrong
#     "000011112222333",  # wrong(15 цифр)
#     "9999-8888-7777-6666",  # OK
#     "1111 2222 3333 4444 extra",  # wrong(є літери)
#     "5555-6666-7777-8888",  # OK
# ]

# hidden_passwords = []

# for password in bad_passwords:
#     password = password.replace(" ", "")
#     password = password.replace("-", "")

#     if password.isdigit() and len(password) == 16:
#         password = password[:4] + ("*" * 8) + password[-4:]
#         hidden_passwords.append(password)

# print(hidden_passwords)

# ------------------------------------------------------------------------------------------------

# Завдання 3
#
#  Створіть систему з роботою даними студентів. Кожен
# студент має: ім’я, прізвище, вік, спеціальність, та список
# оцінок
#
# Додайте такий функціонал:
#
# 1. додати нового студента
# 2. переглянути всіх студентів
# 3. знайти студента за прізвищем
# 4. додати оцінку студенту
# 5. показати середній бал студента
# 6. видалити студента
# 7. вихід

students = []
names = []
surnames = []
ages = []
specialties = []
grades_list = []

while True:
    print(
        "\nФУНКЦІЇ \n1. додати нового студента \n2. переглянути всіх студентів \n3. знайти студента за прізвищем \
          \n4. додати оцінку студенту \n5. показати середній бал студента \n6. видалити студента \n7. вихід"
    )

    function = int(input("Виберіть функцію з меню: "))

    if function == 7:
        print("Завершення програми")
        break

    if function == 1:
        name = input("Введіть ім'я студента: ")
        if name.isalpha():
            names.append(name)
        else:
            print("Ім'я введенне неправильно, спробуйте ще раз")
            continue

        surname = input("Введіть прізвище студента: ")
        if surname.isalpha():
            surnames.append(surname)
        else:
            print("Прізвище введенне неправильно, спробуйте ще раз")
            continue

        age = int(input("Введіть вік студента: "))
        if age > 0:
            ages.append(age)
        else:
            print("Введенний неправильний вік, спробуйте ще раз")
            continue

        specialty = input("Введіть спеціальність студента: ")
        specialties.append(specialty)

        grades = input("Введіть оцінки студента (через пробіл): ")
        grades = grades.split()
        grades_digit = []

        for grade in grades:
            grade = int(grade)
            grades_digit.append(grade)

        grades_list.append(grades_digit)

        new_student = []

        new_student.append(name)
        new_student.append(surname)
        new_student.append(age)
        new_student.append(specialty)
        new_student.append(grades_digit)

        students.append(new_student)

    if function == 2:
        for i, student in enumerate(students):
            print(f"Судент {i + 1} -- {student}")
