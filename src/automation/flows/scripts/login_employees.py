import os
import dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.login_employees_page import LoginEmployee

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
    login_pg = LoginEmployee(driver)
    login_pg.open_page()
    login_pg.login(LOGIN_USER, LOGIN_PASSWORD)

finally:
    pass