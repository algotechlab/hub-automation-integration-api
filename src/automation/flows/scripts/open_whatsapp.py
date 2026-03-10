import os
import time
import dotenv
from selenium import webdriver
from pages.customer_home_page import Home
from pages.login_employees_page import LoginEmployee
from selenium.webdriver.chrome.options import Options

# 1. Carrega variáveis
dotenv.load_dotenv()
LOGIN_USER = os.getenv('USER')
LOGIN_PASSWORD = os.getenv('PASSWORD')

# 2. Configurar o Browser
chrome_options = Options()
chrome_options.add_argument('--start-maximized')
chrome_options.add_argument('--incognito')

driver = webdriver.Chrome(options = chrome_options)

# Execução
try:
    # Fazendo login
    login_pg = LoginEmployee(driver)
    login_pg.open_page()
    login_pg.login(LOGIN_USER, LOGIN_PASSWORD)

    # Acessando página dos employees
    home_pg = Home(driver)
    home_pg.open_page()
    home_pg.open_whatsapp()

finally:
    print('Processo finalizado.')
    time.sleep(5)