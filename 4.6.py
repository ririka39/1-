
# ЗАДАЧА 6
print("="*50)
print("ЗАДАЧА 6")
print("Условие: Вычислить сумму 1³ + 2³ + 3³ + ... + n³")
print("-" * 50)
n = int(input("Введите число n: "))
summa = 0
print("\nВычисление:")
for i in range(1, n + 1):
    kub = i ** 3
    summa += kub
    print(f"{i}³ = {kub}, текущая сумма = {summa}")
print(f"\nИтоговая сумма кубов от 1³ до {n}³ = {summa}")
print()