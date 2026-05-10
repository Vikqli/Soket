def main():
    print("Введите N и M (количество строк и столбцов):")
    n, m = map(int, input().split())
    print(f"\nВведите план замка ({n} строк по {m} чисел):")
    castle = []
    for i in range(n):
        row = list(map(int, input().split()))
        castle.append(row)
        if castle[0][0] == 0:
            print("Impossible (начальная комната закрыта)")
            return
    if castle[n - 1][m - 1] == 0:
        print("Impossible (конечная комната закрыта)")
        return
    dp = [[0] * m for _ in range(n)]
    dp[0][0] = 1
    for i in range(n):
        for j in range(m):
            if castle[i][j] == 0:
                continue
            if i > 0:  # если не первая строка
                if castle[i - 1][j] == 1:  # и комната сверху открыта
                    dp[i][j] += dp[i - 1][j]  # добавляем пути сверху
            if j > 0:  # если не первый столбец
                if castle[i][j - 1] == 1:  # и комната слева открыта
                    dp[i][j] += dp[i][j - 1]  # добавляем пути слева
    result = dp[n - 1][m - 1]
    if result == 0:
        print("Невозможно (нет пути от начала до конца)")
    else:
        print(f"\nКоличество маршрутов: {result}")
if __name__ == "__main__":
    main()
