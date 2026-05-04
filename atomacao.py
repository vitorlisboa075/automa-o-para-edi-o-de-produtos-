from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

servico = Service(ChromeDriverManager().install())
navegador = webdriver.Chrome(service=servico)
try:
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
    for numero in range(7964, 11962):
           
            time.sleep(1)
            busca = navegador.find_element(By.XPATH, '/html/body/div[2]/section[2]/div/div[2]/div[2]/div[1]/div[1]/div/div[1]/div/div[2]/div/input')
            busca.clear()
            busca.send_keys(str(numero))
            botao = WebDriverWait(navegador, 10).until(
            EC.element_to_be_clickable((By.ID, "produtos_btnFiltrar"))

            )
            navegador.execute_script("arguments[0].click();", botao)
            

            


            try:
                time.sleep(1)
                navegador.find_element(By.XPATH,'//*[@id="listaProdutos"]/table/tbody/tr[1]').click()
           
                WebDriverWait(navegador, 10).until(
                    EC.element_to_be_clickable((By.XPATH, '/html/body/div[6]/div/div/div[2]/div/div/form/ul/li[2]/a'))
                    ).click()
            except:
                print(f"❌ Produto {numero} não encontrado, pulando...")
                continue
            #--------------------------------------------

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


            if codigo == "1":
                    #faz a edição do codigo interno do produto
                    navegador.find_element(By.ID, "produtos_linkAlterarTrib").click()
                    time.sleep(1)
                    navegador.find_element(By.XPATH,'//*[@id="listPickerConfigTrib"]/tbody/tr[1]/td[2]/span').click()
                    time.sleep(1)
                    navegador.find_element(By.XPATH,'/html/body/div[6]/div/div/div[3]/div/div[2]/button[1]').click()
                    
                    try:
                        botao = WebDriverWait(navegador, 2).until(
                        EC.element_to_be_clickable((By.XPATH, "//button[text()='Sim']"))
                        )
                        botao.click()
                    except:
                        pass

                    
                    print(numero)

            else:
                    print("Pula pro próximo")
                    navegador.find_element(By.XPATH,'/html/body/div[6]/div/div/div[3]/div/div[2]/button[1]').click()
                    try:
                        botao = WebDriverWait(navegador, 2).until(
                        EC.element_to_be_clickable((By.XPATH, "//button[text()='Sim']"))
                        )
                        botao.click()
                    except:
                        pass
                    print(numero)
        #
except :
    print(f"❌ Erro no produto {numero}: {e}")
    pass

  
        
time.sleep(20)  # espera 10 segundos
driver.quit()