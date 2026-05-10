import unittest
import random

def create_list_for_test(size):
    original = [random.randint(1, 100) for _ in range(size)]
    result = []
    for i in range(len(original)):
        result.append(original[i])
        if i < len(original) - 1:
            result.append(original[i] + original[i + 1])
    return original, result


class TestListModification(unittest.TestCase):

    def test_empty_list(self):
        original, result = create_list_for_test(0)
        self.assertEqual(original, [])
        self.assertEqual(result, [])
        print("Тест №1: пустой список= +")

    def test_single_element(self):
        original, result = create_list_for_test(1)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0], original[0])
        print("Тест №2: пустой список= +")

    def test_two_elements(self):
        random.seed(42)
        original, result = create_list_for_test(2)

        self.assertEqual(len(result), 3)
        self.assertEqual(result[1], original[0] + original[1])
        print("Тест №3: пустой список= +")

    def test_three_elements(self):
        original, result = create_list_for_test(3)
        self.assertEqual(len(result), 5)

        # Проверяем что суммы соседей правильные
        self.assertEqual(result[1], result[0] + result[2])
        self.assertEqual(result[3], result[2] + result[4])
        print("Тест №4: пустой список= +")
if __name__ == "__main__":
    run_tests()