import urllib.request

PAGINAS = ["http://mi-web"]

for pagina in PAGINAS:
    try:
        urllib.request.urlopen(pagina, timeout=5)
    except Exception as error:
        print(f"🚨 Se cayó {pagina}\nMotivo: {error}")
