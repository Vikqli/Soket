def min_coins_dp(coins, target):
    table = [float('inf')] * (target + 1)
    table[0] = 0
    for current_sum in range(1, target + 1):
        for coin in coins:
            if coin <= current_sum:
                option = table[current_sum - coin] + 1

                if option < table[current_sum]:
                    table[current_sum] = option
    if table[target] != float('inf'):
        return table[target]
    else:
        return None
def find_combination(coins, target, table):
    combination = []
    current_sum = target
    while current_sum > 0:
        for coin in coins:
            if coin <= current_sum:
                if table[current_sum] == table[current_sum - coin] + 1:
                    combination.append(coin)
                    current_sum -= coin
                    break
    return combination
def main():
    print("Введите количество монет и сумму через пробел:")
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
    result = min_coins_dp(coins, target)
    table = [float('inf')] * (target + 1)
    table[0] = 0
    for current_sum in range(1, target + 1):
        for coin in coins:
            if coin <= current_sum:
                option = table[current_sum - coin] + 1
                if option < table[current_sum]:
                    table[current_sum] = option
    if result is not None:
        print(f"Можно получить сумму {target}")
        print(f"Минимальное количество монет: {result}")
        combination = find_combination(coins, target, table)
        print(f" Пример как получить {target}: ", end="")
        print(" + ".join(map(str, combination)))
if __name__ == "__main__":
    main()