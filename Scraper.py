import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import sys

print("Iniciando coleta...")

if len(sys.argv) > 1:
    total_paginas =  int(sys.argv[1])
else:
    total_paginas = 5

produtos = []

for pagina in range(1, total_paginas + 1):  # pega 5 páginas

    url = f"https://books.toscrape.com/catalogue/page-{pagina}.html"

    print(f"Acessando página {pagina}")

    response = requests.get(url)

    time.sleep(1)

    if response.status_code != 200:
        print("Erro ao acessar página")
        continue

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.select(".product_pod")

    for book in books:

        try:
            nome = book.h3.a["title"]
            preco = book.select_one(".price_color").text
            link = book.h3.a["href"]

            produtos.append({
                "Produto": nome,
                "Preco": preco,
                "Link": "https://books.toscrape.com/catalogue/" + link
            })

        except:
            print("Erro ao processar produto")

print("Total de produtos:", len(produtos))

df = pd.DataFrame(produtos)

df.to_excel("produtos.xlsx", index=False)

print("Arquivo produtos.xlsx criado")