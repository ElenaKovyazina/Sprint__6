import pytest
from selenium import webdriver

@pytest.fixture
def driver():
    # Инициализируем драйвер Firefox (или Chrome, если используешь его)
    # Если наставник просит запускать в конкретном браузере, укажи его здесь
    driver = webdriver.Firefox()
    
    # Устанавливаем размер окна на весь экран, чтобы все кнопки были видны
    driver.maximize_window()
    
    # Передаем драйвер в тест
    yield driver
    
    # После завершения теста закрываем браузер
    driver.quit()
