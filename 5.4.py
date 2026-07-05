# ЗАДАЧА 4
print("="*60)
print("ЗАДАЧА 4")
print("Условие: Переставить два слова в строке местами")
print("-" * 60)
s = input("Введите два слова, разделённых пробелом: ")
space = s.find(" ")
first = s[:space]
second = s[space + 1:]
result = second + " " + first
print(f"Исходная строка: '{s}'")
print(f"Первое слово: '{first}'")
print(f"Второе слово: '{second}'")
print(f"Результат: '{result}'")
print()