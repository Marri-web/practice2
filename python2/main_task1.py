import math

def calculate_z(m):
    if m < -2:
        return "Помилка: m+2 повинно бути >= 0"
    elif m == -2:
        return "Помилка: Ділення на нуль"
    else:
        z = 1 / math.sqrt(m + 2)
        return z

def calculate_total_distance(n):
    if not isinstance(n, int) or n <= 0:
        return "Помилка: n має бути натуральним числом (ціле, > 0)"

    initial_distance = 10.0
    daily_increase_factor = 1.10
    total_distance = 0.0
    current_distance = initial_distance

    for day in range(1, n + 1):
        total_distance += current_distance
        current_distance *= daily_increase_factor

    return total_distance

if __name__ == "__main__":
    print("--- Демонстрація Завдання 1.1: Обчислення z ---")
    try:
        m_input = float(input("Введіть значення m: "))
        result_z = calculate_z(m_input)
        print(f"Значення виразу z = 1 / sqrt({m_input}+2) дорівнює: {result_z}")
    except ValueError:
        print("Помилка: Введено некоректне числове значення для m.")

    print("\n" + "-"*40 + "\n")

    print("--- Демонстрація Завдання 1.2: Обчислення сумарного шляху ---")
    try:
        n_input = int(input("Введіть кількість днів (n): "))
        result_distance = calculate_total_distance(n_input)
        print(f"Сумарний шлях спортсмена за {n_input} днів становить: {result_distance:.2f} км")
    except ValueError:
        print("Помилка: Введено некоректне ціле число для n.")