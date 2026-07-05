# ЗАДАЧА 14
# n-е число Фибоначчи

print("Задача 14")
print("Программа вычисляет n-е число Фибоначчи")
print("Последовательность: 0, 1, 1, 2, 3, 5, 8, 13, ...")
print("-" * 50)

# Вводим номер числа Фибоначчи
n = int(input("Введите номер числа Фибоначчи n: "))

if n == 0:
    result = 0
    print(f"\nφ₀ = {result}")
elif n == 1:
    result = 1
    print(f"\nφ₁ = {result}")
else:
    # Начинаем с φ₀ и φ₁
    prev = 0  # φ₀
    curr = 1  # φ₁

    print(f"\nВычисление:")
    print(f"  φ₀ = {prev}")
    print(f"  φ₁ = {curr}")

    # Вычисляем числа с 2 по n
    for i in range(2, n + 1):
        next_val = prev + curr  # следующее число = сумма двух предыдущих
        prev = curr  # сдвигаем: предыдущее становится текущим
        curr = next_val  # текущее становится следующим
        print(f"  φ_{i} = {prev} + {curr - prev} = {curr}")

    print(f"\nφ_{n} = {curr}")