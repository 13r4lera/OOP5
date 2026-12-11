#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from typing import TypeVar, Union

T = TypeVar("T", bound=Union[int, float])


def average(values: list[T]) -> float:
    if not values:
        raise ValueError("Список не должен быть пустым")

    return sum(values) / len(values)
