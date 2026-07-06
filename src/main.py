import requests
from bs4 import BeautifulSoup
import psycopg2
import os
import csv

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")

def inicializarDB():
    conn = psycopg2.connect(host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        dbname=DB_NAME)

    return conn

conn = inicializarDB()

def meterDatos(datos):
    cur = conn.cursor()
    query = "INSERT INTO libros VALUES (%s, %s, %s, %s)"
    #query2 = "DELETE FROM libros"

    #cur.execute(query2)
    for libro in datos:
        url = datos[libro][0]
        precio = datos[libro][1]
        stock = datos[libro][2]
        cur.execute(query, (libro, precio, url, stock))

    conn.commit()

def meterEnCSV(datos):
    lista = []
    lista.append(['título', 'precio', 'url', 'stock'])
    for libro in datos:
        lista.append([libro, datos[libro][1], datos[libro][0], datos[libro][2]])

    with open('libros.csv', mode='w', newline='') as archivo:
        escritor = csv.writer(archivo)
        for i in lista:
            escritor.writerow(i)

url = "https://books.toscrape.com/"
sesion = requests.Session()
response = sesion.get(url)
response.encoding = 'utf-8'
soup = BeautifulSoup(response.text, "html.parser")

print(soup.title.text)
libros = soup.find_all("article", class_="product_pod")
precios = soup.find_all("div", class_="product_price")
stocks = soup.find_all("p", class_="instock availability")
datos = {} # Diccionario título - link
print(len(libros))
for i, libro in enumerate(libros):
    titulo = libro.h3.a['title'].strip()
    # print(titulo)
    datos[titulo] = (url + libro.h3.a['href'].strip(), precios[i].p.text.strip(), stocks[i].text.strip())

url = "https://books.toscrape.com/catalogue/"
i = 2
while response.status_code != 404:
    url2 = url + f"page-{i}.html"
    response = sesion.get(url2)
    response.encoding = 'utf-8'
    if response.status_code == 404:
        break
    soup = BeautifulSoup(response.text, "html.parser")
    libros = soup.find_all("article", class_="product_pod")
    precios = soup.find_all("div", class_="product_price")
    stocks = soup.find_all("p", class_="instock availability")
    for j, libro in enumerate(libros):
        titulo = libro.h3.a['title'].strip()
        # print(titulo)
        datos[titulo] = (url + libro.h3.a['href'].strip(), precios[j].p.text.strip(), stocks[j].text.strip())
    print(i)
    i += 1


for libro in datos:
    print(libro + " -> " + datos[libro][1] + " -> " + datos[libro][0])

# print("Metiendo a la Base de Datos")
# meterDatos(datos)
# print("Datos introducidos con éxito")

print("Metiendo AL CSV")
meterEnCSV(datos)
print("Datos introducidos con éxito")

