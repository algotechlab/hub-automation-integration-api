from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time

class Home(BasePage):
    def __init__(self, driver):
        super().__init__(driver) # Passa o driver para a classe mãe
        self.url = 'https://dgbarbershop.com.br/home'
        self.EXIT_BUTTON = (By.XPATH, '//button[text()="Sair"]')
        self.SCHEDULE_BUTTON = (By.XPATH, '//button[text()="Agendar agora"]')
        self.CATALOG_BUTTON = (By.XPATH, '//button[text()="Explorar serviços"]')
        self.WHATSAPP_BUTTON = (By.XPATH, '//button[text()="Chamar no WhatsApp"]')

    def open_page(self):
        self.driver.get(self.url)

    def open_whatsapp(self):
        self.is_clickable(self.WHATSAPP_BUTTON).click()
        self.driver.switch_to.window(self.driver.window_handles[-1])
        self.url_contains_text('wa.me/5561991084160')
        print('O whatsapp foi aberto corretamente.')
    
    def open_catalog(self):
        self.is_clickable(self.CATALOG_BUTTON).click()
        self.url_contains_text('/catalog')
        print('O catálogo foi aberto corretamente')

    def schedule_haircut(self):
        pass