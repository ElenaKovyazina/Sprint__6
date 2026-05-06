import allure
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
from locators import OrderPageLocators

class OrderPage(BasePage):

    @allure.step("Заполнить данные пользователя")
    def fill_personal_data(self, name, surname, address, metro_index, phone):
        # Заполняем данные
        self.wait_for_element(OrderPageLocators.NAME_ORDER)
        self.send_keys_to_element(OrderPageLocators.NAME_ORDER, name)
        self.send_keys_to_element(OrderPageLocators.SURNAME_ORDER, surname)
        self.send_keys_to_element(OrderPageLocators.ADDRESS_ORDER, address)
               
        # Выбираем метро из выпадающего списка по индексу
        self.select_metro_station(metro_index)
        
        # Вводим телефон и нажимаем кнопку "Далее"
        self.send_keys_to_element(OrderPageLocators.PHONE_ORDER, phone)
        self.click_on_element(OrderPageLocators.NEXT_BUTTON)

        
    @allure.step("Выбрать станцию метро по индексу {index}")
    def select_metro_station(self, index):
        index_int = int(index)
        
        self.click_on_element(OrderPageLocators.METRO_FIELD)
        self.wait_for_element(OrderPageLocators.METRO_STATION)

        stations = self.driver.find_elements(*OrderPageLocators.METRO_STATION)
        
        self.driver.execute_script("arguments[0].scrollIntoView();", stations[index_int])
        stations[index_int].click()

    

    @allure.step("Заполнить данные об аренде")
    def fill_rent_data(self, date, duration_index, comment):
        
        self.send_keys_to_element(OrderPageLocators.DATE_ORDER, date)
        self.send_keys_to_element(OrderPageLocators.DATE_ORDER, Keys.ENTER)

        self.select_rent_duration(duration_index)

        self.click_on_element(OrderPageLocators.BLACK_CHECKBOX)
        self.send_keys_to_element(OrderPageLocators.COMMENT_INPUT, comment)
        self.click_on_element(OrderPageLocators.FINAL_BUTTON_ORDER)

        self.wait_for_element(OrderPageLocators.BUTTON_YES)
        self.click_on_element(OrderPageLocators.BUTTON_YES)
        
    @allure.step("Выбрать срок аренды по индексу {index}")
    def select_rent_duration(self, index):
        index_int = int(index)
        
        self.click_on_element(OrderPageLocators.RENT_DURATION_FIELD)

        self.wait_for_element(OrderPageLocators.PERIOD_OPTIONS)
        options = self.driver.find_elements(*OrderPageLocators.PERIOD_OPTIONS)
       
        options[index_int].click()
        

    @allure.step("Проверить появление окна об успешном заказе")
    def is_order_confirmed_visible(self):
        self.wait_for_element(OrderPageLocators.SUCCESS_ORDER_TITLE)
        return self.driver.find_element(*OrderPageLocators.SUCCESS_ORDER_TITLE).is_displayed()
        

