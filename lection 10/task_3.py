# Из набора тестов задания task_2 создайте один тест с параметрами, используя @pytest.mark.parametrize
# Промаркируйте 1 параметр из выборки как smoke, а 1 набор данных скипните

import pytest


def all_division(*arg1):

    division = arg1[0]
    for i in arg1[1:]:
        division /= i
    return division


@pytest.mark.parametrize("args, expected", [
        pytest.param((1, 2, 3, 4), 0.04, marks=pytest.mark.smoke, id="normal"),
        pytest.param((5, 0), ZeroDivisionError, marks=pytest.mark.skip, id="zero_div"),
        pytest.param((-10, 2), -5, id="negative"),
        pytest.param((100,), 100, id="single"),
        pytest.param((2, 4), 0.5, id="simple")])
def test_all_division(args, expected):
    if expected is ZeroDivisionError:
        with pytest.raises(ZeroDivisionError):
            all_division(*args)
    else:
        assert round(all_division(*args), 2) == expected
