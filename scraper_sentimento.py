# scraper_sentimento.py
import requests
from bs4 import BeautifulSoup
import os
from openai import OpenAI
from dotenv import load_dotenv
import pandas as pd

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

URL = "https://quotes.toscrape.com"
r = requests.get(URL)
soup = BeautifulSoup(r.text, "html.parser")
quotes = [q.text.strip() for q in soup.select(".quote span.text")]

resultados = []
for q in quotes[:30]:
    prompt = f"Classifique a emoção desta frase em 'Positiva', 'Neutra' ou 'Negativa': {q}"
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}],
        max_tokens=20
    )
    sentimento = resp.choices[0].message["content"].strip()
    resultados.append({"frase": q, "sentimento": sentimento})

df = pd.DataFrame(resultados)
df.to_csv("sentimentos.csv", index=False)
print("Salvo em sentimentos.csv")
