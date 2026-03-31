from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time
from selenium.webdriver.common.by import By

servico = Service(ChromeDriverManager().install())
navegador = webdriver.Chrome(service=servico)

navegador.get("https://v4.egestor.com.br/produtos/#/produtos")

    # fazer login
navegador.find_element(By.ID, "log_subdominio").send_keys("armazemshopmotos")
navegador.find_element(By.ID, "log_login").send_keys("vitor")
navegador.find_element(By.ID, "log_senha" ).send_keys("vitor03")
navegador.find_element(By.XPATH,'//*[@id="form-login"]/div[1]/div[6]/input').click()

navegador.maximize_window() 

time.sleep(1) 
navegador.find_element(By.XPATH,'//*[@id="linkMenuProdutos"]').click()

# Pesquisa o produto
time.sleep(1)
navegador.find_element(By.XPATH, '/html/body/div[2]/section[2]/div/div[2]/div[2]/div[1]/div[1]/div/div[1]/div/div[2]/div/input' ).send_keys("10614")
navegador.find_element(By.ID, 'produtos_btnFiltrar').click()




time.sleep(1)
navegador.find_element(By.XPATH,'//*[@id="listaProdutos"]/table/tbody/tr[1]').click()
time.sleep(1)
navegador.find_element(By.XPATH,'/html/body/div[6]/div/div/div[2]/div/div/form/ul/li[2]/a').click()

# Pega o valor do codigo interno do produto
container = navegador.find_element(
    By.CLASS_NAME, "configTribPrincipal"
)

texto = container.text
print(texto)

for linha in texto.split("\n"):
    if "Código interno" in linha:
        codigo = linha.split(":")[-1].strip()
        print("Código:", codigo)
#---------------------------------------------------

# Verifica o codigo do produto 
if codigo == "1":
   #faz a edição do codigo interno do produto
   navegador.find_element(By.ID, "produtos_linkAlterarTrib").click()
   time.sleep(1)
   navegador.find_element(By.XPATH,'//*[@id="listPickerConfigTrib"]/tbody/tr[1]/td[2]/span').click()
   time.sleep(2)
   navegador.find_element(By.XPATH,'/html/body/div[6]/div/div/div[3]/div/div[2]/button[1]').click()

else:
    print("Pula pro próximo")
    navegador.find_element(By.XPATH,'/html/body/div[6]/div/div/div[3]/div/div[2]/button[1]').click()



time.sleep(20)  # espera 10 segundos
driver.quit()