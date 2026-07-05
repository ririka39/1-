# ЗАДАЧА 5
print("="*50)
print("ЗАДАЧА 5")
print("Условие: Сначала вводится N, затем N чисел. Найти их сумму.")
print("-" * 50)
N = int(input("Введите количество чисел N: "))
print(f"Введите {N} чисел (каждое на новой строке):")
summa = 0
for i in range(1, N + 1):
    num = int(input(f"Число {i}: "))
    summa += num
print(f"Сумма {N} чисел = {summa}")
print()

