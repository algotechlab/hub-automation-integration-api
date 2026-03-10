import os
import time
import dotenv
from selenium import webdriver
from pages.employees_page import Employee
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
    employee_pg = Employee(driver)
    employee_pg.open_page()
    employee_pg.click_add_employee_button()
    employee_pg.add_active_employee('Mateus', 'Salvador', '61993723654', 'senhateste123', 'Barbeiro')

finally:
    print('Processo finalizado.')
    time.sleep(5)