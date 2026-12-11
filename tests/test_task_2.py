#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pytest

from tasks.task_2.average.module import average
from tasks.task_2.main import main


def test_integers() -> None:
    assert average([10, 20, 30, 40, 50]) == 30.0


def test_floats() -> None:
    assert average([1.5, 2.5, 3.5, 4.5]) == 3.0


def test_negative() -> None:
    assert average([-10, -20, -30]) == -20.0


def test_single_value() -> None:
    assert average([5]) == 5.0


def test_empty_list() -> None:
    values: list[int] = []

    with pytest.raises(ValueError):
        average(values)


def test_main(capsys: pytest.CaptureFixture[str]) -> None:
    main()

    output = capsys.readouterr().out

    assert "Среднее значение: 30.0" in output
    assert "Среднее значение: 3.0" in output
    assert "Ошибка: Список не должен быть пустым" in output
