#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Вариант 12. Универсальная функция подсчёта среднего.
# Реализуйте функцию, вычисляющую среднее значение для списка
# чисел типа int или float, используя ограничение типа (bound).

from tasks.task_2.average.module import average


def main() -> None:
    integers: list[int] = [10, 20, 30, 40, 50]
    floats: list[float] = [1.5, 2.5, 3.5, 4.5]

    print(f"Список целых чисел: {integers}")
    print(f"Среднее значение: {average(integers)}")

    print(f"\nСписок вещественных чисел: {floats}")
    print(f"Среднее значение: {average(floats)}")

    try:
        empty: list[int] = []
        average(empty)
    except ValueError as error:
        print(f"\nОшибка: {error}")


if __name__ == "__main__":
    main()
