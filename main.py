import requests
from bs4 import BeautifulSoup
import os

#Chiede all'utente il link della pagina  (è fatto principalmente per wikipedia ma altri siti potrebbero funzionare) da cui fare lo scraping
#Asks the users the link of the page to (it's mainly made for Wikipedia but other sites might work) scrape from
get_link = input("Insert the link you want to scrape: ")

#Esegue una richiesta GET al sito e ottiene il contenuto html della pagina come stringa
#Executes a GET request to the site and obtains the html content of the page as a string
r = requests.get(get_link).text

#Se un file chiamato "Index.html" esiste già lo elimina, altrimenti lo crea
#If a file called "Index.html" already exists it will delete it, otherwise it will create one
if os.path.exists("index.html"):
    os.remove("index.html")
else:
    create_html = open("index.html", "x")

#Scrive il contenuto html scaricato dentro il file "Index.html"
#Writes the html content downloaded inside the "Index.html" file
with open("index.html", "w", encoding="utf-8") as f:
    f.write(r)

#Apre il file "Index.html" e lo da al parser di BeautifulSoup per analizzarne la struttura e parsarla
#Opens the "Index.html" file and gives it to the parser of Beautifulsoup to analyze its structure and parses it
with open("index.html", encoding="utf-8") as fp:
    soup = BeautifulSoup(fp, 'html.parser')

