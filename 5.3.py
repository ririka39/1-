# ЗАДАЧА 3
print("="*60)
print("ЗАДАЧА 3")
print("Условие: Разрезать строку на две равные части и переставить их местами")
print("-" * 60)
s = input("Введите строку: ")
n = len(s)
mid = (n + 1) // 2
first = s[:mid]
second = s[mid:]
result = second + first
print(f"Строка: '{s}'")
print(f"Длина строки: {n}")
print(f"Середина (индекс {mid}):")
print(f"  Первая часть: '{first}' ({len(first)} симв.)")
print(f"  Вторая часть: '{second}' ({len(second)} симв.)")
print(f"Результат (вторая + первая): '{result}'")
print()