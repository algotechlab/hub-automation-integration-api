from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time

class Employee(BasePage):
    def __init__(self, driver):
        super().__init__(driver) # Passa o driver para a classe mãe
        self.url = 'https://dgbarbershop.com.br/admin/employees/'
        # Atributos da tela inicial da tela de employees
        self.ADD_EMPLOYEE_BUTTON = (By.XPATH, '//button[@aria-label="Adicionar Funcionário"]')
        self.EDIT_EMPLOYEE_BUTTON = (By.XPATH, '//button[@title="Editar"]')
        self.SEARCH_EMPLOYEE_INPUT = (By.ID, 'search')
        self.CONFIRM_REMOVE_EMPLOYEE_BUTTON = (By.XPATH, '//button[@type="button"][text()="Excluir"]')

        # Atributos que surgem no formulário para adição de employees
        self.INPUT_NAME_EMPLOYEE = (By.ID, 'name')
        self.INPUT_LAST_NAME_NEW_EMPLOYEE = (By.ID, 'last_name')
        self.INPUT_PHONE_NEW_EMPLOYEE = (By.ID, 'phone')
        self.INPUT_PASSWORD_NEW_EMPLOYEE = (By.ID, 'password')
        self.INPUT_ROLE_NEW_EMPLOYEE = (By.ID, 'role')
        self.INPUT_CHECKBOX_IS_ACTIVE_NEW_EMPLOYEE = (By.ID, 'is_active')
        self.SAVE_NEW_EMPLOYEE_BUTTON = (By.XPATH, '//button[@type="submit"]')

    def open_page(self):
        self.driver.get(self.url)

    def click_add_employee_button(self):
        self.is_clickable(self.ADD_EMPLOYEE_BUTTON).click()
        self.is_clickable(self.INPUT_CHECKBOX_IS_ACTIVE_NEW_EMPLOYEE)
        print('O formulário para adicionar um novo funcionário foi aberto.')

    def add_active_employee(self, name, last_name, phone, pw, role):
        self.is_clickable(self.INPUT_NAME_EMPLOYEE).send_keys(name)
        self.is_clickable(self.INPUT_LAST_NAME_NEW_EMPLOYEE).send_keys(last_name)
        self.is_clickable(self.INPUT_PHONE_NEW_EMPLOYEE).send_keys(phone)
        self.is_clickable(self.INPUT_PASSWORD_NEW_EMPLOYEE).send_keys(pw)
        self.is_clickable(self.INPUT_ROLE_NEW_EMPLOYEE).send_keys(role)
        self.is_clickable(self.SAVE_NEW_EMPLOYEE_BUTTON).click()

    def add_inactive_employee(self, name, last_name, phone, pw, role):
        self.is_clickable(self.INPUT_NAME_EMPLOYEE).send_keys(name)
        self.is_clickable(self.INPUT_LAST_NAME_NEW_EMPLOYEE).send_keys(last_name)
        self.is_clickable(self.INPUT_PHONE_NEW_EMPLOYEE).send_keys(phone)
        self.is_clickable(self.INPUT_PASSWORD_NEW_EMPLOYEE).send_keys(pw)
        self.is_clickable(self.INPUT_ROLE_NEW_EMPLOYEE).send_keys(role)
        self.is_clickable(self.INPUT_CHECKBOX_IS_ACTIVE_NEW_EMPLOYEE).click()
        self.is_clickable(self.SAVE_NEW_EMPLOYEE_BUTTON).click()

    def _get_remove_button_xpath(self, name):
        return (By.XPATH, f'//tr[contains(., "{name}")]//button[@title="Excluir"]')
    
    def _get_edit_button_xpath(self, name):
        return (By.XPATH, f'//tr[contains(., "{name}")]//button[@title="Editar"]')

    def edit_employee(self, employee_name, name = None, last_name = None, phone = None, pw = None, role = None, active = True):

        selector = self._get_edit_button_xpath(employee_name)
        
        self.is_clickable(selector).click()

        checkbox = self.is_clickable(self.INPUT_CHECKBOX_IS_ACTIVE_NEW_EMPLOYEE)

        if name:
            self.is_clickable(self.INPUT_NAME_EMPLOYEE).clear()
            self.is_clickable(self.INPUT_NAME_EMPLOYEE).send_keys(name)
        
        if last_name:
            self.is_clickable(self.INPUT_LAST_NAME_NEW_EMPLOYEE).clear()
            self.is_clickable(self.INPUT_LAST_NAME_NEW_EMPLOYEE).send_keys(last_name)
        
        if phone:
            self.is_clickable(self.INPUT_PHONE_NEW_EMPLOYEE).clear()
            self.is_clickable(self.INPUT_PHONE_NEW_EMPLOYEE).send_keys(phone)
        
        if pw:
            self.is_clickable(self.INPUT_PASSWORD_NEW_EMPLOYEE).send_keys(pw)
        
        if role: 
            self.is_clickable(self.INPUT_ROLE_NEW_EMPLOYEE).clear()
            self.is_clickable(self.INPUT_ROLE_NEW_EMPLOYEE).send_keys(role)
        
        if checkbox.is_selected() != active:
            self.is_clickable(self.INPUT_CHECKBOX_IS_ACTIVE_NEW_EMPLOYEE).click()
            print(f'Status de "Ativo" alterado para: {active}')
        else:
            print(f'O checkbox já estava no estado desejado (Ativo = {active}.)')
            
        self.is_clickable(self.SAVE_NEW_EMPLOYEE_BUTTON).click()

    def search_employee():
        pass

    def remove_employee(self, name):
        selector = self._get_remove_button_xpath(name)
        self.is_clickable(selector).click()
        self.is_clickable(self.CONFIRM_REMOVE_EMPLOYEE_BUTTON).click()