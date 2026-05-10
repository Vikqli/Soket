def w():
    result = []
    for w in range(1, 101):
        if (w % 3 == 0 or w % 4 == 0) and not (w % 3 == 0 and w % 4 == 0):
            result.append(w)
    return result

if __name__ == "__main__":
    numbers = w()
    print("Числа от 1 до 100, которые делятся на 3 ИЛИ на 4, но НЕ на оба:")
    print(numbers)
    print(f"Всего найдено: {len(numbers)} чисел")