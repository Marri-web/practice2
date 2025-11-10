import math
from distance_module import calculate_total_distance


def calculate_z(m):
    if m < -2:
        return "Помилка: m+2 повинно бути >= 0"
    elif m == -2:
        return "Помилка: Ділення на нуль"
    else:
        z = 1 / math.sqrt(m + 2)
        return z


if __name__ == "__main__":

    print("--- Завдання 2: Демонстрація Функції 1 (main_task2.py) ---")
    try:
        m_input = float(input("Введіть значення m: "))
        result_z = calculate_z(m_input)
        print(f"Значення виразу z = 1 / sqrt({m_input}+2) дорівнює: {result_z}")
    except ValueError:
        print("Помилка: Введено некоректне числове значення для m.")

    print("\n" + "-" * 40 + "\n")

    print("--- Завдання 2: Демонстрація Функції 2 (З модуля distance_module.py) ---")
    try:
        n_input = int(input("Введіть кількість днів (n): "))
        result_distance = calculate_total_distance(n_input)
        if isinstance(result_distance, str) and "Помилка" in result_distance:
            print(result_distance)
        else:
            print(f"Сумарний шлях спортсмена за {n_input} днів становить: {result_distance:.2f} км")
    except ValueError:
        print("Помилка: Введено некоректне ціле число для n.")