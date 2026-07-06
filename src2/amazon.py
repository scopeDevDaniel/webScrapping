from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://amazon.es")
print(driver.title)

busqueda = "ssd"

# Espera a que aparezca el botón y lo acepta
try:
    boton_aceptar = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((By.ID, "sp-cc-accept"))
    )
    boton_aceptar.click()
except:
    pass  # Si no aparece el banner, continúa

WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "twotabsearchtextbox"))
)

barraBusqueda = driver.find_element(By.ID, "twotabsearchtextbox")
barraBusqueda.send_keys(busqueda)
barraBusqueda.submit()
print(driver.title)


j = 0
v = 0
datos = {}
siguiente = ""
siguiente_prev = ""
while True:
    v += 1
    resultados = driver.find_elements(By.CSS_SELECTOR, "div.a-section.a-spacing-base.desktop-grid-content-view")

    for i in resultados:
        try:
            a = i.find_element(By.CSS_SELECTOR, "a.a-link-normal.s-line-clamp-4.s-link-style.a-text-normal")
            url = a.get_attribute("href")
            h2 = i.find_element(By.TAG_NAME, "h2")

            span1 = i.find_element(By.CSS_SELECTOR, "span.a-price")
            span2 = span1.find_element(By.CSS_SELECTOR, "span.a-offscreen")
                
            precio = span1.find_element(By.CSS_SELECTOR, "span.a-price-whole")
            fraccion = span1.find_element(By.CSS_SELECTOR, "span.a-price-fraction")
            simbolo = span1.find_element(By.CSS_SELECTOR, "span.a-price-symbol")

            if not precio.text or not fraccion.text or not simbolo.text:
                continue
            print("-------------------------------------------------------------")
            print(h2.text)
            print(url)
            print(precio.text + "," + fraccion.text + " " + simbolo.text)
            print("-------------------------------------------------------------")
            j += 1
            print(j)
            datos[j] = [h2.text, precio.text, fraccion.text, simbolo.text, simbolo.text]
            
        except:
            print("asihudvchbjsnokp")
            continue

    
    try:
        a = driver.find_element(By.CSS_SELECTOR, "a.s-pagination-next")
        siguiente = a.get_attribute("href")

    except:
        siguiente = None

    if not siguiente or v >= 10:
        break;

    driver.get(siguiente)
    time.sleep(5)


driver.quit()
