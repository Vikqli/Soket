students = [
    ["Иванов", 85, 90, 78, 92, 88],
    ["Петров", 76, 82, 94, 70, 85],
    ["Сидоров", 95, 88, 92, 96, 89],
    ["Смирнов", 65, 70, 72, 68, 71],
    ["Кузнецов", 91, 87, 93, 90, 94]
]
# Список для хранения результатов
results = []
for student in students:
    name = student[0]
    grades = student[1:]
    # Считаем средний балл
    avg = sum(grades) / len(grades)
    # Считаем дисперсию
    sum_sq_diff = 0
    for grade in grades:
        sum_sq_diff += (grade - avg) ** 2
    variance = sum_sq_diff / (len(grades) - 1)
    results.append([name, grades, avg, variance])

# Сортируем по среднему баллу (от большего к меньшему)
for i in range(len(results)):
    for j in range(i + 1, len(results)):
        if results[i][2] < results[j][2]:  # сравниваем средние баллы
            results[i], results[j] = results[j], results[i]

max_avg = results[0][2]
max_avg_name = results[0][0]

max_var = results[0][3]
max_var_name = results[0][0]
for student in results:
    if student[3] > max_var:
        max_var = student[3]
        max_var_name = student[0]

print("РЕЙТИНГ СТУДЕНТОВ ПО СРЕДНЕМУ БАЛЛУ")
print("Место  ФИО\t\tОценки\t\t\tСр.балл  Дисперсия")
for i, student in enumerate(results, 1):
    name = student[0]
    grades = " ".join(str(g) for g in student[1])
    avg = round(student[2], 2)
    var = round(student[3], 2)
    print(f"{i:<6} {name:<12} {grades:<20} {avg:<8} {var:<8}")
print("СТАТИСТИКА")
print(f"Наибольший средний балл: {max_avg_name} - {round(max_avg, 2)}")
print(f"Наибольшая дисперсия: {max_var_name} - {round(max_var, 2)}")