import pytest
import requests

@pytest.fixture(scope="class")
def api_session():
    """
        Фикстура для создания и закрытия сессии requests.Session.
        Используется на уровне класса для оптимизации запросов.
        """
    session = requests.Session()
    session.base_url = "https://jsonplaceholder.typicode.com"
    yield session
    session.close()

"""
Аналогично работает:

@pytest.fixture(scope='session')
def api_session():
    # Фикстура для создания сессии requests.Session с базовым URL.
    session = requests.Session()
    session.base_url = 'https://jsonplaceholder.typicode.com'
    yield session
    session.close()
"""

