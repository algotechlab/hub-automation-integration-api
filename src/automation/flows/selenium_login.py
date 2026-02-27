# utf-8
"""
PROJETO: Automação de Login 
OBJETIVO:
- Abrir o site
- Digitar telefone
- Clicar em entrar
- Manter o navegador aberto após execução

Link:
https://dgbarbershop.com.br/login-user
"""

# =============================
# IMPORTAÇÕES
# =============================

from selenium import webdriver
# webdriver = controlador do navegador (abre, controla e interage)

from selenium.webdriver.common.by import By
# By = forma de localizar elementos (ID, XPATH, NAME, etc)

from selenium.webdriver.support.ui import WebDriverWait
# WebDriverWait = espera até um elemento aparecer ou estar pronto

from selenium.webdriver.support import expected_conditions as EC
# expected_conditions = condições esperadas (clicável, visível, etc)

from selenium.webdriver.edge.options import Options
# Options = configurações do navegador


# =============================
# FUNÇÃO: INICIAR NAVEGADOR
# =============================

def iniciar_navegador():
    """
    Responsável por:
    - iniciar o navegador Edge
    - manter o navegador aberto mesmo após o fim do script

    Conceito importante:
    detach = desacoplar o navegador do Python
    Ou seja, o navegador não fecha quando o código termina
    """

    options = Options()

    options.add_experimental_option("detach", True)
    # detach = True -> mantém o navegador aberto após execução

    browser = webdriver.Edge(options=options)

    browser.maximize_window()
    # maximize_window = maximizar a janela

    return browser


# =============================
# FUNÇÃO: ACESSAR SITE
# =============================

def acessar_site(browser):
    """
    Abre a página de login

    browser.get() = ir até uma URL
    """

    browser.get("https://dgbarbershop.com.br/login-user")


# =============================
# FUNÇÃO: REALIZAR LOGIN
# =============================

def realizar_login(browser, telefone):
    """
    Responsável por:
    - localizar campo de telefone
    - digitar o telefone
    - localizar botão entrar
    - clicar no botão

    Parâmetro:
    telefone = número que será digitado automaticamente
    """

    wait = WebDriverWait(browser, 10)
    # Espera até 10 segundos por elementos

    # =============================
    # CAMPO TELEFONE
    # =============================

    campo_telefone = wait.until(
        EC.presence_of_element_located((By.ID, "phone"))
    )
    """
    presence_of_element_located = elemento está presente no HTML

    Não garante que está clicável, apenas que existe
    """

    campo_telefone.clear()
    # clear = limpar campo antes de digitar

    campo_telefone.send_keys(telefone)
    # send_keys = simular digitação

    # =============================
    # BOTÃO ENTRAR
    # =============================

    botao_entrar = wait.until(
        EC.element_to_be_clickable((By.XPATH, '//button[contains(text(),"Entrar")]'))
    )
    """
    element_to_be_clickable = garante que o elemento pode ser clicado

    XPATH:
    //button[contains(text(),"Entrar")]
    -> procura um botão com o texto "Entrar"
    """

    botao_entrar.click()
    # click = clicar no botão

    print("Login iniciado com sucesso.")


# =============================
# EXECUÇÃO DO PROGRAMA
# =============================

browser = iniciar_navegador()

acessar_site(browser)

realizar_login(browser, "5561981781026")

def clicar_agendar_agora(browser):
    """
    Função responsável por clicar no botão "Agendar agora"

    O que essa função faz:
    - espera o botão aparecer na tela
    - garante que ele está clicável
    - realiza o clique

    Parâmetro:
    browser = instância do navegador (Edge, Chrome, etc.)

    Por que usamos WebDriverWait?
    - porque o site pode demorar para carregar
    - evita erro de elemento não encontrado

    Traduções importantes:
    - wait = espera
    - until = até que
    - clickable = clicável
    - click = clicar
    """

    wait = WebDriverWait(browser, 10)
    # Cria uma "espera inteligente" de até 10 segundos

    botao_agendar = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, '//button[@aria-label="Agendar agora"]')
        )
    )
    """
    XPATH explicado:

    //button → procura qualquer botão na página

    [@aria-label="Agendar agora"] →
    pega o botão que tem esse atributo específico

    Tradução:
    "pegue o botão que tem aria-label igual a Agendar agora"

    Isso é melhor que texto porque:
    - não quebra fácil
    - mais estável
    """

    botao_agendar.click()
    # Executa o clique

    print("Clique em 'Agendar agora' realizado com sucesso.")
