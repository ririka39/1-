# ЗАДАЧА 7
print("="*50)
print("ЗАДАЧА 7")
print("Условие: Вычислить n! (факториал)")
print("-" * 50)
n = int(input("Введите число n: "))
fact = 1
print("\nВычисление:")
for i in range(2, n + 1):
    fact *= i
    print(f"Умножаем на {i}, текущий факториал = {fact}")
print(f"\n{n}! = {fact}")
print()

