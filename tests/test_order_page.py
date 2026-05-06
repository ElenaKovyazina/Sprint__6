import pytest
import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage
from locators import MainPageLocators


class TestOrderPage:

    @allure.title('Проверка позитивного сценария заказа самоката')
    @pytest.mark.parametrize(
        'order_button, name, surname, address, metro_index, phone, date, duration_index, comment',       
        [
            # Передаем сам локатор кнопки как объект
            (MainPageLocators.ORDER_BUTTON_TOP, "Петр", "Петров", "г Москва ул Фрунзенская д 8 кв 100", 3, "89009562010", "25.05.2026", 2, "Позвоните, как привезете заказ"),
            (MainPageLocators.ORDER_BUTTON_LOWER, "Анна", "Иванова", "г Москва ул Мира", 5, "89115552233", "09.08.2026", 0, "") 
        ]
    )
    def test_order_scooter_success(self, driver, order_button, name, surname, address, metro_index, phone, date, duration_index, comment):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.open_page()
        main_page.accept_cookies()

        main_page.click_order_button(order_button)

        order_page.fill_personal_data(name, surname, address, metro_index, phone)
        order_page.fill_rent_data(date, duration_index, comment)

        assert order_page.is_order_confirmed_visible()
