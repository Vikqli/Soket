writers = { "Пушкин": "Руслан и Людмила",
    "Толстой": "Анна Каренина",
    "Чехов": "Чайка",
    "Гоголь": "Ревизор" }
right = 0
for author, work in writers.items():
    answer = input(f"Кто автор произведения '{work}'? ")
    if answer.lower() == author.lower():
        right += 1

print(f"Правильных ответов: {right}")