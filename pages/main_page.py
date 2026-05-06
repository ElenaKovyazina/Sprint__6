import allure
from locators import MainPageLocators
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class MainPage(BasePage):
        
    @allure.step("Открываем страницу сервиса «Яндекс.Самокат»")
    def open_page(self):
        self.open_url("https://qa-scooter.praktikum-services.ru/")

    @allure.step("Принимаем кукки")
    def accept_cookies(self):
        try:
            self.click_on_element(MainPageLocators.COOKIE)
        except:
            pass

    @allure.step("Нажать на вопрос в FAQ с индексом {index}")
    def click_question(self, index: int):
        locator = MainPageLocators.FAQ_QUESTIONS_ITEMS[index]
        self.scroll_to_element(locator)
        self.wait_for_element(locator)
        self.click_on_element(locator)

    @allure.step("Получить текст ответа на вопрос в FAQ с индексом {index}")
    def get_answer_text(self, index: int) -> str:
        locator = MainPageLocators.FAQ_ANSWERS_ITEMS[index]
        self.wait_for_element(locator)
        return self.get_text_on_element(locator)  
    
    @allure.step("Нажать верхнюю кнопку «Заказать»")
    def click_top_order_button(self):
        self.wait_for_element(MainPageLocators.ORDER_BUTTON_TOP)
        self.click_on_element(MainPageLocators.ORDER_BUTTON_TOP)

    @allure.step("Нажать нижнюю кнопку «Заказать»")
    def click_lower_order_button(self):
        self.scroll_to_element(MainPageLocators.ORDER_BUTTON_LOWER)
        self.wait_for_element(MainPageLocators.ORDER_BUTTON_LOWER)
        self.click_on_element(MainPageLocators.ORDER_BUTTON_LOWER)

    @allure.step("Нажать на логотип «Самокат»")
    def click_scooter_logo(self):
        self.click_on_element(MainPageLocators.LOGO_SCOOTER)

    @allure.step("Нажать на логотип «Яндекс»")
    def click_yandex_logo(self):
        self.click_on_element(MainPageLocators.LOGO_YANDEX)   

    @allure.step("Переключиться на новую вкладку и дождаться загрузки Дзена")
    def switch_to_dzen(self):
        self.switch_to_last_tab()
        self.wait_for_url_contains("dzen.ru")
        
    @allure.step("Нажать на кнопку заказа")
    def click_order_button(self, button_locator):
       
        self.scroll_to_element(button_locator)
        self.wait_for_element(button_locator)
        self.click_on_element(button_locator)