# ЗАДАЧА 17
# Стандартное отклонение последовательности

print("Задача 17")
print("Программа вычисляет стандартное отклонение последовательности")
print("Формула: σ = √( (∑(xᵢ - x̄)²) / n )")
print("-" * 50)

print("Вводите натуральные числа (0 для завершения):")
print("-" * 30)

# Собираем все числа в список (для стандартного отклонения нужно хранить все данные)
numbers = []
a = int(input("Число 1: "))

while a != 0:
    numbers.append(a)
    a = int(input(f"Число {len(numbers) + 1}: "))

print("-" * 30)

n = len(numbers)

if n == 0:
    print("Последовательность пуста!")
else:
    # Шаг 1: вычисляем среднее арифметическое
    summa = sum(numbers)
    mean = summa / n

    print(f"Количество чисел: {n}")
    print(f"Сумма чисел: {summa}")
    print(f"Среднее арифметическое: {mean:.4f}")

    # Шаг 2: вычисляем сумму квадратов отклонений
    sum_of_squares = 0
    print("\nВычисление квадратов отклонений:")
    for i, x in enumerate(numbers):
        deviation = x - mean
        square = deviation ** 2
        sum_of_squares += square
        print(f"  {x} - {mean:.4f} = {deviation:.4f}, квадрат = {square:.4f}")

    print(f"\nСумма квадратов отклонений: {sum_of_squares:.4f}")

    # Шаг 3: вычисляем стандартное отклонение
    variance = sum_of_squares / n
    std_dev = variance ** 0.5  # квадратный корень

    print(f"Дисперсия: {variance:.4f}")
    print(f"\nСтандартное отклонение: {std_dev:.4f}")