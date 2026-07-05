# ЗАДАЧА 11
print("\n" + "="*50)
print("ЗАДАЧА 11")
print("Условие: Найти потерянную карточку")
print("-" * 50)
N = int(input("Введите количество карточек N: "))
sum_all = N * (N + 1) // 2
print(f"Сумма всех карточек от 1 до {N} = {sum_all}")
print(f"\nВведите {N - 1} номер оставшихся карточек:")
sum_given = 0
for i in range(1, N):
    num = int(input(f"Карточка {i}: "))
    sum_given += num
print(f"\nСумма имеющихся карточек = {sum_given}")
lost = sum_all - sum_given
print(f"Потерянная карточка = {sum_all} - {sum_given} = {lost}")

print("\n" + "="*50)

