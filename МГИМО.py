countries_str = "Россия.СоединенныеШтатыАмерики.Канада.Австралия.Албания.Ангола.Аргентина"
print(f"Исходная строка: {countries_str}")
countries_list = countries_str.split('.')
print(f"\n2. Полученный список: {countries_list}")
countries_list.sort()
print(f"\n2. Отсортированный список: {countries_list}")
result = []
for country in countries_list:
    count_a = country.lower().count('а')
    if count_a >= 3:
        result.append(country)
        print(f"   Найдено: {country} - букв 'А': {count_a}")
print(f"\n3. Страны с 3+ буквами 'А': {result}")
print("Проверка работы:")
for country in countries_list:
    count = country.lower().count('а')
    has_3_a = "Подходит" if count >= 3 else 'Неподходит'
    print(f"{country:30} - букв 'А': {count} {has_3_a}")