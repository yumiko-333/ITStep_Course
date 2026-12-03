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

bad_passwords = [
    "1234 5678 9012 3456",  # ОК
    " 4444-3333-2222-1111",  # OK
    "abcd efgh ijkl mnop",  # wrong
    "000011112222333",  # wrong(15 цифр)
    "9999-8888-7777-6666",  # OK
    "1111 2222 3333 4444 extra",  # wrong(є літери)
    "5555-6666-7777-8888",  # OK
]

hidden_passwords = []

for password in bad_passwords:
    password = password.strip()

    if password.isalpha():
        bad_passwords.remove(password)

    if len(password) != 16:
        bad_passwords.remove(password)

    if "-" in password:
        index = password.index("-")
        index = " "
