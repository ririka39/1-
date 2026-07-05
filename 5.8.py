# ЗАДАЧА 8
print("="*60)
print("ЗАДАЧА 8")
print("Условие: Развернуть символы между первым и последним вхождением 'h'")
print("-" * 60)
s = input("Введите строку (буква 'h' встречается минимум 2 раза): ")
first_h = s.find("h")
last_h = s.rfind("h")
middle = s[first_h + 1:last_h]
reversed_middle = middle[::-1]
result = s[:first_h + 1] + reversed_middle + s[last_h:]
print(f"Исходная строка: '{s}'")
print(f"Первое 'h' на индексе: {first_h}")
print(f"Последнее 'h' на индексе: {last_h}")
print(f"Середина (между h): '{middle}'")
print(f"Перевёрнутая середина: '{reversed_middle}'")
print(f"Результат: '{result}'")
print()