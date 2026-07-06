from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import undetected_chromedriver as uc
import random
from database import *

driver = uc.Chrome(version_main=149)
# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://idealista.com")
print(driver.title)

busqueda = "Madrid, Madrid"

## Espera a que aparezca el botón y lo acepta
#try:
#    boton_aceptar = WebDriverWait(driver, 15).until(
#        EC.element_to_be_clickable((By.ID, "sp-cc-accept"))
#    )
#    boton_aceptar.click()
#except:
#    pass  # Si no aparece el banner, continúa
#
WebDriverWait(driver, 60).until(
    EC.presence_of_element_located((By.ID, "didomi-notice-agree-button"))
)
boton = driver.find_element(By.ID, "didomi-notice-agree-button")
boton.click()

WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "campoBus"))
)

time.sleep(random.uniform(2, 5))

barraBusqueda = driver.find_element(By.ID, "campoBus")
barraBusqueda.send_keys(busqueda)
time.sleep(random.uniform(2, 5))
barraBusqueda.submit()

# buscar = driver.find_element(By.ID, "btn-free-search")
# buscar.click()

print(driver.title)


j = 0
v = 0
datos = {}
valores = []
siguiente = ""
siguiente_prev = ""
while True:
    print("dfasd")
    # v += 1
    print(v)
    resultados = driver.find_elements(By.CSS_SELECTOR, "article.item")

    for i in resultados:
        try:
            a = i.find_element(By.CSS_SELECTOR, "a.item-link")
            nombre_piso = a.text
            url = a.get_attribute("href")
            span = i.find_element(By.CSS_SELECTOR, "span.item-price.h2-simulated")
            precio_actual = span.text.replace("€", "").replace(".", "")

            div = i.find_element(By.CSS_SELECTOR, "div.item-detail-char")
            detalles = div.find_elements(By.CSS_SELECTOR, "span.item-detail")
            
            metros_cuadrados = None
            habitaciones = None
            planta = None
            garaje = False

            for k in detalles:
                if "m²" in k.text.lower():
                    metros_cuadrados = k.text.replace("m²", "").strip()
                if "hab." in k.text.lower():
                    habitaciones = k.text.replace("hab.", "").strip()
                if "planta" in k.text.lower():
                    planta = k.text
                if "garaje" in k.text.lower():
                    garaje = True
            
            if metros_cuadrados:
                precio_m2 = int(precio_actual)/int(metros_cuadrados)
            
            print("--------------------------------------------------\n")
            print(nombre_piso)
            print("Precio actual:", precio_actual)
            if metros_cuadrados:
                print("m²:", metros_cuadrados)
            if habitaciones:
                print("Habitaciones:", habitaciones)
            print(planta)
            if garaje:
                print("Garaje incluido")
            else:
                print("Sin garaje o sin especificar")
            v += 1
            print(v)
            print("--------------------------------------------------\n")
                
            time.sleep(random.uniform(2, 5))
            valores.append((nombre_piso, int(precio_actual), garaje, url, planta, int(habitaciones), int(metros_cuadrados), float(precio_m2), "compra"))
        except:
            print("asihudvchbjsnokp")
            continue
        
    insertarDatos(valores)
    break
    
#    try:
#        a = driver.find_element(By.CSS_SELECTOR, "a.s-pagination-next")
#        siguiente = a.get_attribute("href")
#
#    except:
#        siguiente = None
#
#    if not siguiente or v >= 10:
#        break;
#
#    driver.get(siguiente)
#    time.sleep(5)
#

driver.quit()
