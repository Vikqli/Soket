import random


def create_and_modify_list():

    try:
        n = int(input("Введите размер списка: "))
        if n <= 0:
            raise ValueError("Размер должен быть положительным числом")

        original = [random.randint(1, 100) for _ in range(n)]
        print(f"Исходный список: {original}")

        result = []
        for i in range(len(original)):
            result.append(original[i])
            if i < len(original) - 1:
                result.append(original[i] + original[i + 1])

        print(f"Результат: {result}")
        return result

    except ValueError as e:
        print(f"Ошибка ввода: {e}")
    except Exception as e:
        print(f"Неожиданная ошибка: {e}")
    return []


if __name__ == "__main__":
    print("программа для задания №9 ")
    create_and_modify_list()