# ЗАДАЧА 10
# Обмен местами минимального и максимального элемента

print("Задача 10")
print("Программа меняет местами минимальный и максимальный элементы списка")
print("(все элементы списка должны быть различны)")
print("-" * 50)

# Вводим список чисел
s = input("Введите список чисел через пробел (все элементы различны): ")
A = list(map(int, s.split()))

print(f"\nИсходный список: {A}")

# Находим индексы минимума и максимума
min_index = 0
max_index = 0

for i in range(1, len(A)):
    if A[i] < A[min_index]:
        min_index = i
    if A[i] > A[max_index]:
        max_index = i

print(f"\nНайденные элементы:")
print(f"  Минимальный: A[{min_index}] = {A[min_index]}")
print(f"  Максимальный: A[{max_index}] = {A[max_index]}")

# Меняем местами
A[min_index], A[max_index] = A[max_index], A[min_index]

print(f"\nРезультат после обмена: {A}")

print("\nПрограмма завершена!")