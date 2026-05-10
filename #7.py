text = input("Введите текст: ")
count = {}

for s in text:
    if s in count:
        count[s] += 1
    else:
        count[s] = 1

print(count)