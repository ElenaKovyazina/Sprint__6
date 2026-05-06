import pytest
import allure
from pages.main_page import MainPage



class TestMainPage:

    @allure.title("Проверка перехода на главную страницу при клике на логотип «Самоката»")
    def test_logo_scooter_returns_to_main_page(self, driver):
        main_page = MainPage(driver)
        main_page.open_page()
        
        # Переходим на страницу заказа, чтобы проверить возврат на главную
        main_page.click_top_order_button()
        main_page.click_scooter_logo()

        expected_url = 'https://qa-scooter.praktikum-services.ru/'
        
        assert main_page.get_current_url() == expected_url

    @allure.title("Проверка перехода в Дзен при клике на логотип Яндекса")
    def test_logo_yandex_redirect(self, driver):
        main_page = MainPage(driver)
        main_page.open_page()
        main_page.accept_cookies()
        
        main_page.click_yandex_logo()

        main_page.switch_to_dzen()
        
        assert "dzen.ru" in main_page.get_current_url()