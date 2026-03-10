from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time

class LoginCustomer(BasePage):
    def __init__(self, driver):
        super().__init__(driver) # Passa o driver para a classe mãe
        self.url = 'https://dgbarbershop.com.br/login-user'
        self.USER = (By.ID, 'phone')
        self.LOGIN_BUTTON = (By.XPATH, '//button[@type="submit"]')
    
    def open_page(self):
        self.driver.get(self.url)

    def login(self, barber_user):
        self.is_visible(self.USER).send_keys(barber_user)
        self.is_clickable(self.LOGIN_BUTTON).click()
        time.sleep(5)