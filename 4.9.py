# ЗАДАЧА 9
print("="*50)
print("ЗАДАЧА 9")
print("Условие: Подсчитать количество нулей среди введённых чисел")
print("-" * 50)
N = int(input("Введите количество чисел N: "))
print(f"Введите {N} чисел (каждое на новой строке):")
count_zero = 0
for i in range(1, N + 1):
    num = int(input(f"Число {i}: "))
    if num == 0:
        count_zero += 1
        print(f"  → Это ноль! (всего нулей: {count_zero})")
    else:
        print(f"  → Это не ноль")
print(f"\nКоличество нулей среди введённых чисел = {count_zero}")
print()