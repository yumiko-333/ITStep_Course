# ● Видалення знаків пунктуації з рядка: ,.?!;:
# ● Підрахунок кількості голосних у рядку
# ● Перевірка чи є рядок паліндромом(читається
# однаково задом наперед)


def remove_punctuation(prompt: str) -> str:
    punctuation_marks = [",", ".", "?", "!", ";", ":"]
    for mark in punctuation_marks:
        if mark in prompt:
            prompt = prompt.replace(mark, "")

    return prompt
