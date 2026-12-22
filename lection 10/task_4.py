# Создайте класс с тестами и напишите фикстуры в conftest.py:
# 1) Фикстуру для класса и используйте её. Например, печать времени начала выполнения класса с тестами и окончания
# 2) Фикстуру для конкретного теста и используйте её не для всех тестов. Например, время выполнения теста.

import pytest


@pytest.mark.usefixtures('class_time')
class Test:
    def test_1(self):
        pass

    @pytest.mark.usefixtures('test_time')
    def test_2(self):
        pass

    @pytest.mark.usefixtures('test_time')
    def test_3(self, a=2, b=4):
        assert a + b == 6