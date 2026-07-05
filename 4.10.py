# ЗАДАЧА 10
print("="*50)
print("ЗАДАЧА 10")
print("Условие: Вывести лесенку из чисел")
print("-" * 50)
n = int(input("Введите число n (1-9): "))
print(f"\nЛесенка из {n} ступенек:")
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()
