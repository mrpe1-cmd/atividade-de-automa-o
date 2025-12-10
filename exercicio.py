from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Iniciar o navegador
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# 1. Acessar o Google
driver.get("https://www.google.com")

time.sleep(2)

# 2. Pesquisar por "Clima hoje na minha cidade"
campo_pesquisa = driver.find_element("name", "q")
campo_pesquisa.send_keys("Clima hoje na minha cidade")
campo_pesquisa.send_keys(Keys.RETURN)

time.sleep(3)

# 3. Tirar print da previsão
driver.save_screenshot("previsao.png")

# Fechar o navegador
driver.quit()
