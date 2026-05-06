import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Ожидание видимости элемента")
    def wait_for_element(self, locator):
        return WebDriverWait(self.driver, 15).until(EC.visibility_of_element_located(locator))

    @allure.step("Клик по элементу")
    def click_on_element(self, locator):
        WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(locator)).click()

    @allure.step("Поиск элемента")
    def find_element(self, locator):
        return self.driver.find_element(*locator)
    
    @allure.step("Получение текста на элементе")
    def get_text_on_element(self, locator): 
        element = self.wait_for_element(locator)
        return element.text
    
    @allure.step("Ввод текста в элемент")
    def send_keys_to_element(self, locator, text): 
        element=WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
        element.send_keys(text)
    
    @allure.step("Скролл к элементу")
    def scroll_to_element(self, locator):
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Открыть страницу")
    def open_url(self, url):
        self.driver.get(url)

    @allure.step("Переключиться на последнюю вкладку")
    def switch_to_last_tab(self):
        tabs = self.driver.window_handles
        self.driver.switch_to.window(tabs[-1])

    @allure.step("Ожидание, что URL содержит: {url_part}")
    def wait_for_url_contains(self, url_part):
        return WebDriverWait(self.driver, 20).until(EC.url_contains(url_part))
    
    @allure.step("Получить текущий URL страницы")
    def get_current_url(self):
        return self.driver.current_url

