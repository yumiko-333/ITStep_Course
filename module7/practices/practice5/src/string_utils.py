# ● Видалення знаків пунктуації з рядка: ,.?!;:
# ● Підрахунок кількості голосних у рядку
# ● Перевірка чи є рядок паліндромом(читається
# однаково задом наперед)


def remove_punctuation(text: str) -> str:
    punctuation_marks = [",", ".", "?", "!", ";", ":"]
    for mark in punctuation_marks:
        if mark in text:
            text = text.replace(mark, "")

    return text


def count_vowels(text: str) -> int:
    vowels = ["a", "e", "o", "i", "u", "а", "о", "е", "у", "і", "и"]
    count = 0

    for symbol in text.lower():
        if symbol in vowels:
            count += 1

    return count


def is_palidrome(text: str) -> bool:
    if text == text[::-1]:
        return True

    else:
        return False


#  Додатково у файлі string_utils.py напишіть код
# перевірки роботи функцій: користувач вводить назву
# функції та рядок, потрібно вивести результат.
#
#  Ця перевірка не повинна запускатись при імпорті в
# іншому файл

if __name__ == "__main__":
    print("ФУНКЦІЇ")
    print("1. видалити знаки пунктуації")
    print("2. порахувати голосні")
    print("3. перевірити на паліндром")

    text = input("\nВведіть рядок: ")
    option = int(input("Введіть номер функції: "))

    if option == 1:
        text = remove_punctuation(text)
        print(text)

    elif option == 2:
        count = count_vowels(text)
        print(f"В вашому рядку -- {count} голосних")

    elif option == 3:
        is_text_palidrome = is_palidrome(text)
        if is_text_palidrome:
            print("Ваш текст -- паліндром")

        else:
            print("Ваш текст не паліндром")
