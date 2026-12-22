import time
from datetime import datetime
import pytest

@pytest.fixture(scope='class')
def class_time():
    start = datetime.now()
    print(f'\nНачало выполнения класса тестов: {start.strftime("%H:%M:%S.%f")[:-3]}')
    yield
    end = datetime.now()
    print(f'\nОкончание выполнения класса тестов: {end.strftime("%H:%M:%S.%f")[:-3]}')
    print(f'Длительность класса: {end - start}')

@pytest.fixture
def test_time():
    start = time.perf_counter()
    yield
    print(f'\nВремя выполнения теста: {time.perf_counter() - start:.6f} сек')