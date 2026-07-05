# ЗАДАЧА 6
print("="*60)
print("ЗАДАЧА 6")
print("Условие: Найти индекс второго вхождения буквы 'f'")
print("-" * 60)
s = input("Введите строку: ")
first_f = s.find("f")
second_f = s.find("f", first_f + 1) if first_f != -1 else -1
print(f"Строка: '{s}'")
if first_f == -1:
    print("Результат: -2 (буква 'f' не встречается ни разу)")
elif second_f == -1:
    print("Результат: -1 (буква 'f' встречается только один раз)")
else:
    print(f"Первое вхождение 'f': индекс {first_f}")
    print(f"Второе вхождение 'f': индекс {second_f}")
    print(f"Результат: {second_f}")
print()