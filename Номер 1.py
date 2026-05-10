import random
def generate_numbers():
    numbers = []
    for _ in range(5):
        numbers.append(random.randint(1, 10))
    for _ in range(10):
        numbers.append(random.randint(10, 30))
    return numbers
def test_generate_numbers():
    result = generate_numbers()
    print("Сгенерированные числа:", result)
    if len(result) == 15:
        print("Тест длины: ПРОЙДЕН (15 чисел)")
    else:
        print("Тест длины: НЕ ПРОЙДЕН")
    all_in_range = all(1 <= num <= 30 for num in result)
    if all_in_range:
        print("Тест диапазона: ПРОЙДЕН (все числа от 1 до 30)")
    else:
        print("Тест диапазона: НЕ ПРОЙДЕН")
    count_1_10 = sum(1 for num in result if 1 <= num <= 10)
    count_10_30 = sum(1 for num in result if 11 <= num <= 30)

    if count_1_10 == 5 and count_10_30 == 10:
        print("Тест распределения чисел: ПРОЙДЕН (5 чисел от 1-10, 10 чисел от 10-30)")
    else:
        print(f"Тест распределения чисел: НЕ ПРОЙДЕН ({count_1_10} от 1-10, {count_10_30} от 10-30)")
if __name__ == "__main__":
    test_generate_numbers()
