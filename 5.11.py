# ЗАДАЧА 11
print("="*60)
print("ЗАДАЧА 11")
print("Условие: Заменить все буквы 'h' на 'H', кроме первого и последнего вхождения")
print("-" * 60)
s = input("Введите строку (буква 'h' встречается минимум 2 раза): ")
first_h = s.find("h")
last_h = s.rfind("h")
if first_h != -1 and last_h != -1 and first_h != last_h:
    middle = s[first_h + 1:last_h]
    middle_replaced = middle.replace("h", "H")
    result = s[:first_h + 1] + middle_replaced + s[last_h:]
    print(f"Исходная строка: '{s}'")
    print(f"Первое 'h' на индексе: {first_h} (остаётся 'h')")
    print(f"Последнее 'h' на индексе: {last_h} (остаётся 'h')")
    print(f"Середина: '{middle}' → после замены: '{middle_replaced}'")
    print(f"Результат: '{result}'")
else:
    print("Ошибка: буква 'h' встречается менее 2 раз")
    print(f"Результат: {s}")