# ЗАДАЧА 5
print("="*60)
print("ЗАДАЧА 5")
print("Условие: Найти индекс(ы) буквы 'f' в строке")
print("-" * 60)
s = input("Введите строку: ")
first_f = s.find("f")
last_f = s.rfind("f")
print(f"Строка: '{s}'")
print(f"Первое вхождение 'f': индекс {first_f}" if first_f != -1 else "Буква 'f' не найдена")
print(f"Последнее вхождение 'f': индекс {last_f}" if last_f != -1 else "")
if first_f == -1:
    print("Результат: (ничего не выводим)")
elif first_f == last_f:
    print(f"Результат: {first_f} (буква 'f' встречается один раз)")
else:
    print(f"Результат: {first_f} {last_f} (первый и последний индекс)")
print()