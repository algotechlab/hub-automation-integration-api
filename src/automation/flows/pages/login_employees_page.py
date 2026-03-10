from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time

class LoginEmployee(BasePage):
    def __init__(self, driver):
        super().__init__(driver) # Passa o driver para a classe mãe
        self.url = 'https://dgbarbershop.com.br/login'
        self.USER = (By.ID, 'phone')
        self.PASSWORD = (By.ID, 'password')
        self.LOGIN_BUTTON = (By.XPATH, '//button[@type="submit"]')
    
    def open_page(self):
        self.driver.get(self.url)

    def login(self, barber_user, barber_pass):
        self.is_visible(self.USER).send_keys(barber_user)
        self.is_visible(self.PASSWORD).send_keys(barber_pass)
        self.is_clickable(self.LOGIN_BUTTON).click()
        time.sleep(5)