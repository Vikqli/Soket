import re
examples = [
    "Московский государственный институт международных отношений",
    "Мама мыла раму"
]
for i, text in enumerate(examples, 1):
    print(f"\nПример {i}:")
    print(f"Текст: '{text}'")
    first_letters = re.findall(r'\b([а-яА-Яa-zA-Z])', text)
    print(f"Первые буквы: {first_letters}")
    abbreviation = ''.join(first_letters).upper()
    print(f"Аббревиатура: {abbreviation}")
    expected = ["МГИМО", "ММР"][i - 1]
    status = "✓ ПРАВИЛЬНО" if abbreviation == expected else "✗ ОШИБКА"
    print(f"Ожидалось: {expected} {status}")
print("Тест с вашим текстом:")
test_text = input("Введите свой текст (или нажмите Enter для примера): ").strip()
if not test_text:
    test_text = "Северо-Западный федеральный университет"
print(f"\nТекст: '{test_text}'")
first_letters = re.findall(r'\b([а-яА-Яa-zA-Z])', test_text)
abbreviation = ''.join(first_letters).upper()
print(f"Аббревиатура: {abbreviation}")
