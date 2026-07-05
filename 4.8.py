# ЗАДАЧА 8
print("="*50)
print("ЗАДАЧА 8")
print("Условие: Вычислить 1! + 2! + 3! + ... + n!")
print("-" * 50)
n = int(input("Введите число n: "))
summa = 0
fact = 1
print("\nВычисление:")
for i in range(1, n + 1):
    fact *= i
    summa += fact
    print(f"{i}! = {fact}, текущая сумма = {summa}")
print(f"\nСумма факториалов от 1! до {n}! = {summa}")
print()