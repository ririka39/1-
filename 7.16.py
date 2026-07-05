# ЗАДАЧА 16
# Ферзи — проверка, бьют ли они друг друга

print("Задача 16")
print("Программа проверяет, бьют ли друг друга 8 ферзей на доске 8×8")
print("Ферзь бьёт по горизонтали, вертикали и диагонали")
print("-" * 50)

# Считываем координаты 8 ферзей
positions = []
print("Введите координаты 8 ферзей (строка и столбец от 1 до 8):")
for i in range(1, 9):
    x, y = map(int, input(f"Ферзь {i} (x y): ").split())
    positions.append((x, y))

print(f"\nКоординаты ферзей: {positions}")

# Проверяем, бьют ли ферзи друг друга
attack = False

print(f"\nПроверка:")
for i in range(8):
    x1, y1 = positions[i]
    for j in range(i + 1, 8):
        x2, y2 = positions[j]

        print(f"  Проверяем ферзей {i + 1} ({x1},{y1}) и {j + 1} ({x2},{y2}):")

        # Проверка по горизонтали
        if x1 == x2:
            print(f"    -> бьют по горизонтали!")
            attack = True
        # Проверка по вертикали
        elif y1 == y2:
            print(f"    -> бьют по вертикали!")
            attack = True
        # Проверка по диагонали (разница по x равна разнице по y)
        elif abs(x1 - x2) == abs(y1 - y2):
            print(f"    -> бьют по диагонали!")
            attack = True
        else:
            print(f"    -> не бьют")

        if attack:
            break
    if attack:
        break

print("\n" + "=" * 50)
if attack:
    print("Результат: YES (ферзи бьют друг друга)")
else:
    print("Результат: NO (ферзи не бьют друг друга)")

print("\nПрограмма завершена!")