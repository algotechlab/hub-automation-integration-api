from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage():
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def is_present(self, locator):
        '''Espera o elemento "nascer"/estar presente no código. Se o elemento estiver lá, o robô avança.'''
        return self.wait.until(EC.presence_of_element_located(locator))
    
    def is_visible(self, locator):
        '''O robô garante que o elemento está no código e tem tamanho maior que zero, ou seja, o humano consegue enxergar na tela do navegador.'''
        return self.wait.until(EC.visibility_of_element_located(locator))
    
    def is_clickable(self, locator):
        '''O robô garante que o elemento está no código, está visível e não está bloqueado por uma tela de carregamento ou desabilitado (disabled)'''
        return self.wait.until(EC.element_to_be_clickable(locator))
    
    def is_invisible(self, locator):
        '''O robô vigia o desaparecimento. Por exemplo, quando clicamos em um salvar e aparece um spinner carregando a tela. Podemos usar este método para esperar o spinner sumir antes de tentar o próximo click.'''
        return self.wait.until(EC.invisibility_of_element_located(locator))
    
    def text_is_present(self, locator, text):
        '''Vigia o texto visível dentro de uma tag e aguarda até que o texto se torne o que desejamos que seja'''
        return self.wait.until(EC.presence_of_element_located((locator, text)))
    
    def text_is_present_in_form(self, locator, text):
        '''Espera um texto estar presente / ser digitado dentro de um campo de formulário'''
        return self.wait.until(EC.presence_of_element_located((locator), text))
    
    def title_tab_is(self, text):
        '''Espera o título da aba ser exatamente igual ao texto'''
        return self.wait.until(EC.title_is(text))

    def title_tab_contains(self, text):
        '''Espera o título da aba conter determinada string'''
        return self.wait.until(EC.title_contains(text))

    def url_is(self, text):
        '''Exige que a URL seja 100% idêntica ao texto fornecido'''
        return self.wait.until(EC.url_to_be(text))

    def url_contains_text(self, text):
        '''Espera que a URL possua uma string'''
        return self.wait.until(EC.url_contains(text))

    def url_changed(self, old_url):
        '''Recebe a URL atual e aguarda até que ela seja alterada'''
        return self.wait.until(EC.url_changes(old_url))