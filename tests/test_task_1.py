#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pytest

from tasks.task_1.main import main
from tasks.task_1.to_str.module import to_str


def test_integer() -> None:
    assert to_str(12) == "12"


def test_float() -> None:
    assert to_str(3.14) == "3.14"


def test_negative() -> None:
    assert to_str(-10) == "-10"


def test_main(capsys: pytest.CaptureFixture[str]) -> None:
    main()

    output = capsys.readouterr().out

    assert output.count("Тип подходит для Union[int, float]") == 2
    assert "Неверный тип" in output
    assert "Результат преобразования: 12" in output
    assert "Результат преобразования: 3.14" in output
