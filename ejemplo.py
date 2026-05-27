from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

#A (Preparar)
driver = webdriver.Chrome()
driver.get("https://edgar7723.github.io/login1/")
#A (Ejecutar)
campos_usuario = driver.find_element(By.CLASS_NAME, "entradaTexto")
campos[0].send_keys("martined2315@gmail.com")
campos[1].send_keys("12345")

driver.find_element(By.ID, "btnIngresar").click()
time.sleep(10)

#A (Verificar)
assert "principal.html" in driver.current_url
print("El login fue exitoso.")

#Limpiar
driver.quit()