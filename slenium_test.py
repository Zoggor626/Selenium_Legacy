from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

navegador = webdriver.Chrome()

# 1ª aba
navegador.get("https://app.pipefy.com/pipes/306474967")

# 2ª aba
navegador.execute_script("window.open('https://docs.google.com/spreadsheets/d/1Ho7A-yF_kR_i7S7U9QjdQxjhWw3N5JyLdgcbWDHXim8/edit?gid=1743629707#gid=1743629707');")

# 3ª aba
navegador.execute_script("window.open('https://app.powerbi.com/groups/me/reports/be08bdf2-a2c6-4140-9a97-bdc9be2f02ce/ReportSection1627db00d0ba56315e90?ctid=faac701c-737d-412a-a2d0-b6134cf7994f&experience=power-bi&redirectedFromSignup=1');")

# 4ª aba
navegador.execute_script("window.open('https://login.sfiec.org.br/');")

navegador.maximize_window()

time.sleep(10)

# Selecionar aba pipefy e fazer login
navegador.switch_to.window(navegador.window_handles[0])  # Selecionar aba
navegador.find_element(By.ID, "username").send_keys("senaibarra.financeiro@sfiec.org.br")
# esperar até o botão "Continuar" estar pronto e clicar nele
botao_continuar = WebDriverWait(navegador, 10).until(
    EC.element_to_be_clickable((By.ID, "kc-login"))
)
botao_continuar.click() #clicar no botão continuar

#Digitar senha
campo_senha = WebDriverWait(navegador, 10).until(
    EC.presence_of_element_located((By.ID, "password"))
)
campo_senha.send_keys("Senai2023##")




#FALTANDO CLICAR EM CONTINUAR NA SENHA PARA TERMINAR O LOGIN DO PIPEFY...

#Pipefy
#senaibarra.financeiro@sfiec.org.br
#Senai2023##


#BI
#mmelima@sfiec.org.br
#009865@A

#Legacy
#07353352302
#v4F$h9B$b8






input("Pressione ENTER para fechar...") #Não fechar o navegador para realizarmos os teste