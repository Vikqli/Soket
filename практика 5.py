# ЗАДАЧА: МИНИМАЛЬНОЕ КОЛИЧЕСТВО МОНЕТ (РЕКУРСИЯ)

def min_coins_recursive(coins, target):

    # Если сумма = 0, значит мы набрали нужную сумму
    if target == 0:
        return 0
    # Если сумма отрицательная, такой вариант не подходит
    if target < 0:
        return None
    # Пока не знаем минимальное количество (ставим очень большое число)
    min_count = float('inf')
    # Пробуем каждую монету
    for coin in coins:
        # Отнимаем монету от суммы
        remaining = target - coin
        # Считаем для оставшейся суммы рекурсивно
        result = min_coins_recursive(coins, remaining)
        # Если получилось найти вариант
        if result is not None:
            # Добавляем текущую монету (1 монета) к результату
            current_count = result + 1
            # Если этот вариант лучше (меньше монет), сохраняем
            if current_count < min_count:
                min_count = current_count
    # Если нашли хоть один вариант
    if min_count != float('inf'):
        return min_count
    else:
        return None

# Основная программа
def main():
    # Входные данные
    print("Введите количество монет и ожидаемую сумму через пробел:")
    print("Пример: 3 11")
    n_str, target_str = input().split()
    n = int(n_str)
    target = int(target_str)

    print("Введите номиналы монет через пробел:")
    print("Пример: 1 5 7")
    coins_input = input().split()
    coins = [int(x) for x in coins_input]

    print()
    print(f"Монеты: {coins}")
    print(f"Сумма: {target}")
    print()

    # Решаем задачу
    result = min_coins_recursive(coins, target)

    # Выводим результат
    if result is not None:
        print(f"Можно получить сумму {target}")
        print(f"Минимальное количество монет: {result}")

        # Показываем пример, как получить сумму
        print(f"Пример как получить {target}: ", end="")

        # Ищем одну из комбинаций
        def find_combination(current_sum, count, combination):
            if current_sum == target and count == result:
                return combination
            if current_sum > target or count > result:
                return None

            for coin in coins:
                new_combination = combination + [coin]
                found = find_combination(current_sum + coin, count + 1, new_combination)
                if found:
                    return found
            return None

        combination = find_combination(0, 0, [])
        if combination:
            print(" + ".join(map(str, combination)))
    else:
        print(f"✗ Невозможно получить сумму {target} этими монетами")
        print(f"✗ Ответ: -1")
# Запуск программы
if __name__ == "__main__":
    main()