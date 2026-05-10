def min_coins_recursive(coins, target):
    if target == 0:
        return 0
    if target < 0:
        return None
    min_count = float('inf')
    for coin in coins:
        remaining = target - coin
        result = min_coins_recursive(coins, remaining)
        if result is not None:
            current_count = result + 1
            if current_count < min_count:
                min_count = current_count
    if min_count != float('inf'):
        return min_count
    else:
        return None
def main():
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
    result = min_coins_recursive(coins, target)
    if result is not None:
        print(f"Можно получить сумму {target}")
        print(f"Минимальное количество монет: {result}")
        print(f"Пример как получить {target}: ", end="")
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
        print(f"Невозможно получить сумму {target} этими монетами")
        print(f"Ответ: -1")
if __name__ == "__main__":
    main()