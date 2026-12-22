# Напишите 5 тестов на функцию all_division. Обязательно должен быть тест деления на ноль.
# Промаркируйте часть тестов. Например, smoke.
# В консоли с помощью pytest сделайте вызов:
# 1) Всех тестов
# 2) Только с маркером smoke
# 3) По маске. Выберите такую маску, чтобы под неё подпадали не все тесты, но больше одного
# Пришлите на проверку файл с тестами и скрины с вызовами и их результаты

import pytest


@pytest.mark.smoke
def test_normal():
    assert round(all_division(1, 2, 3, 4), 2) == 0.04


def test_normal2():
    assert round(all_division(1, 2, 3, 4), 2) != 0.05


@pytest.mark.smoke
def test_zero_div():
    with pytest.raises(ZeroDivisionError):
        all_division(5, 0)


def test_negative():
    assert all_division(-10, 2) == -5


def test_single():
    assert all_division(100) == 100


def all_division(*arg1):

    division = arg1[0]
    for i in arg1[1:]:
        division /= i
    return division