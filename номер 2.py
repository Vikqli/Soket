def q(num1, num2):
    common = []
    for q in str(num1):
        # Если цифра есть во втором числе и еще не добавлена
        if q in str(num2) and q not in common:
            common.append(q)

    return sorted(common)
def test_simple():
    n1 = int(input("Первое число: "))
    n2 = int(input("Второе число: "))

    result = q(n1, n2)

    print("Число 1:", n1)
    print("Число 2:", n2)

    if result:
        print("✓ Общие цифры:", ', '.join(result))
    else:
        print("✗ Общих цифр нет")

if __name__ == "__main__":
    test_simple()