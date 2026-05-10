def push(stack, item):
    stack.append(item)

def pop(stack):
    return stack.pop() if stack else None

def find(stack, value):
    return value in stack

def view(stack):
    return stack[::-1]

def stack_to_queue(stack):
    return stack[:]

def stack_to_deque(stack):
    return stack[:]

def main():
    nums = list(map(int, input("Числа через пробел: ").split()))
    pos_stack, neg_stack = [], []
    for n in nums:
        push(pos_stack, n) if n >= 0 else push(neg_stack, n)
    print(f"Положительные: {view(pos_stack)}")
    print(f"Отрицательные: {view(neg_stack)}")
    stack = pos_stack
    while True:
        print("\n1. Добавить")
        print("2. Удалить")
        print("3. Найти")
        print("4. Просмотреть")
        print("5. В очередь")
        print("6. В дек")
        print("0. Выход")
        choice = input("Выбор: ")
        if choice == '1':
            item = int(input("Число: "))
            push(stack, item)
        elif choice == '2':
            item = pop(stack)
            print(f"Удалено: {item}")
        elif choice == '3':
            item = int(input("Найти: "))
            print(f"Найдено: {find(stack, item)}")
        elif choice == '4':
            print(f"Стек: {view(stack)}")
        elif choice == '5':
            queue = stack_to_queue(stack)
            print(f"Очередь: {queue}")
        elif choice == '6':
            deque = stack_to_deque(stack)
            print(f"Дек: {deque}")
        elif choice == '0':
            break
if __name__ == "__main__":
    main()