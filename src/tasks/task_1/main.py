#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Вариант 12. Проверка типов с объединением Union.
# Напишите функцию:
#
# from typing import Union
#
# def to_str(x: Union[int, float]) -> str:
#     return str(x)
#
# Перед вызовом проверьте, что аргумент относится к типу
# int или float.
# Если условие выполняется, выведите
# «Тип подходит для Union[int, float]»,
# иначе - «Неверный тип».

from tasks.task_1.to_str.module import to_str


def main() -> None:
    values: list[object] = [12, 3.14, "Python"]

    for value in values:
        print(f"Значение: {value}")

        if isinstance(value, (int, float)):
            print("Тип подходит для Union[int, float]")
            print(f"Результат преобразования: {to_str(value)}")
        else:
            print("Неверный тип")

        print()


if __name__ == "__main__":
    main()
