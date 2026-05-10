n = int(input("Введите целое неотрицательное число: "))
numbers = list(range(1, n + 1))

s = {}
for i in range(len(numbers)):
    s[numbers[i]] = numbers[len(numbers) - 1 - i]

print(s)