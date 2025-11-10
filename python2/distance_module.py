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