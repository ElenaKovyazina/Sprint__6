from selenium.webdriver.common.by import By

class MainPageLocators:
    """Локаторы для главной страницы"""
    
    # Куки
    COOKIE = (By.ID, "rcc-confirm-button")
    
    # Логотипы
    LOGO_SCOOTER = (By.CLASS_NAME, "Header_LogoScooter__3lsAR")
    LOGO_YANDEX = (By.XPATH, ".//a[contains(@class, 'LogoYandex')]") 
    
    # Кнопки заказа
    ORDER_BUTTON_TOP = (By.XPATH, ".//div[contains(@class, 'Header_Nav')]//button[text()='Заказать']")
    ORDER_BUTTON_LOWER = (By.XPATH, ".//div[contains(@class, 'Home_FinishButton')]//button[text()='Заказать']")
    
    # FAQ (списки для генерации через индекс)
    FAQ_QUESTIONS_ITEMS = [(By.ID, f"accordion__heading-{i}") for i in range(8)]
    FAQ_ANSWERS_ITEMS = [(By.ID, f"accordion__panel-{i}") for i in range(8)]


class OrderPageLocators:
    """Локаторы для страницы оформления заказа"""

    # Первая форма: "Для кого самокат"
    NAME_ORDER = (By.XPATH, ".//input[@placeholder='* Имя']")
    SURNAME_ORDER = (By.XPATH, ".//input[@placeholder='* Фамилия']")
    ADDRESS_ORDER = (By.XPATH, ".//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_FIELD = (By.XPATH, ".//input[@placeholder='* Станция метро']")
    METRO_STATION = (By.XPATH, ".//li[@class='select-search__row']")
    PHONE_ORDER = (By.XPATH, ".//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, ".//button[text()='Далее']")

    # Вторая форма: "Про аренду"
    DATE_ORDER = (By.XPATH, ".//input[@placeholder='* Когда привезти самокат']")
    RENT_DURATION_FIELD = (By.CLASS_NAME, "Dropdown-root")
    PERIOD_OPTIONS = (By.CSS_SELECTOR, ".Dropdown-option")
    BLACK_CHECKBOX = (By.ID, "black")
    COMMENT_INPUT = (By.XPATH, ".//input[@placeholder='Комментарий для курьера']")
    
    # Кнопка подтверждения заказа и модалка
    FINAL_BUTTON_ORDER = (By.XPATH, ".//div[contains(@class, 'Order_Buttons')]//button[text()='Заказать']")
    BUTTON_YES = (By.XPATH, ".//button[text()='Да']")
    
    # Окно успешного заказа
    SUCCESS_ORDER_TITLE = (By.XPATH, ".//div[contains(@class, 'Order_ModalHeader') and text()='Заказ оформлен']")