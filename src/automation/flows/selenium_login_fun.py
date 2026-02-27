"""
AUTOMAÇÃO COMPLETA DE LOGIN (VERSÃO FINAL)

O QUE ESSE CÓDIGO FAZ:
1. Abre o site
2. Clica no botão "Entrar"
3. Preenche telefone
4. Preenche senha
5. Clica no botão de login
6. Mantém o navegador aberto automaticamente

APRENDIZADOS:
- Uso de ID (melhor prática)
- Espera inteligente (WebDriverWait)
- Configuração do navegador (detach)
"""

# ================================
# IMPORTAÇÕES
# ================================

from selenium import webdriver  # controla o navegador
from selenium.webdriver.common.by import By  # localizar elementos
from selenium.webdriver.support.ui import WebDriverWait  # espera inteligente
from selenium.webdriver.support import expected_conditions as EC  # condições

# IMPORTANTE: configuração do Edge
from selenium.webdriver.edge.options import Options


# ================================
# DADOS DE LOGIN
# ================================

"""
Variáveis = guardam valores na memória
Evite deixar senha fixa em projetos reais
"""

telefone = "5561994261245"
senha = "Binfae@45"


# ================================
# CONFIGURAÇÃO DO NAVEGADOR
# ================================

"""
Options() = configura o navegador antes de abrir

detach = True
→ Faz o navegador NÃO fechar quando o código termina
"""

options = Options()
options.add_experimental_option("detach", True)

driver = webdriver.Edge(options=options)
driver.maximize_window()


# ================================
# ABRIR SITE
# ================================

driver.get("https://dgbarbershop.com.br/")


# ================================
# ESPERA INTELIGENTE
# ================================

"""
WebDriverWait = espera até o elemento aparecer
Evita erro de "elemento não encontrado"
"""

espera = WebDriverWait(driver, 15)


# ================================
# CLICAR NO BOTÃO "ENTRAR"
# ================================

"""
XPATH usado:
Procura botão com aria-label = Entrar
"""

botao_entrar = espera.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//button[@aria-label='Entrar']")
    )
)

botao_entrar.click()
print("✔ Clique no botão entrar")


# ================================
# PREENCHER TELEFONE
# ================================

"""
By.ID = forma mais rápida e segura
id="phone"
"""

campo_telefone = espera.until(
    EC.presence_of_element_located(
        (By.ID, "phone")
    )
)

campo_telefone.send_keys(telefone)
print("✔ Telefone preenchido")


# ================================
# PREENCHER SENHA
# ================================

"""
id="password"
"""

campo_senha = espera.until(
    EC.presence_of_element_located(
        (By.ID, "password")
    )
)

campo_senha.send_keys(senha)
print("✔ Senha preenchida")


# ================================
# CLICAR NO BOTÃO FINAL
# ================================

"""
Botão não tem ID
→ usamos texto "Entrar"
"""

botao_login = espera.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//button[contains(text(), 'Entrar')]")
    )
)

botao_login.click()
print("✔ Login enviado")


# ================================
# FINAL DO SCRIPT
# ================================

"""
Graças ao detach=True:
O navegador NÃO fecha automaticamente
"""