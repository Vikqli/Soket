patterns = ["123", "456", "789"]
text = "abc123def456xyz789qwe"
result = []
i = 0
while i < len(text):
    found = False
    for idx, p in enumerate(patterns, 1):
        if i + len(p) <= len(text) and text[i:i + len(p)] == p:
            result.append(f"({idx};{i})")
            i += len(p)
            found = True
            break
    if not found:
        result.append(text[i])
        i += 1
print("Образцы для поиска (числа):")
for n, p in enumerate(patterns, 1):
    print(f"  P{n}: '{p}'")
print(f"\nНачальный текст: '{text}'")
print(f"Результат: '{''.join(result)}'")
print("\nВизуализация:")
print("Позиция: 01234567890123456789")
print(f"Текст:   {text}")
print(f"Замена:  {''.join(result)}")
print("\nПроверка замен:")
check_positions = [
    ("123", 3, 1),  # "123" на позиции 3 т.е (1;3)
    ("456", 9, 2),  # "456" на позиции 9 т.е (2;9)
    ("789", 15, 3),  # "789" на позиции 15 т.е (3;15)
]
for pattern, pos, num in check_positions:
    print(f"  '{pattern}' на позиции {pos} т.е ({num};{pos})")