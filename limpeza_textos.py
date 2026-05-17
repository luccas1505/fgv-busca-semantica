import json
import re
import html
from bs4 import BeautifulSoup


def limpar_texto(texto):
    texto = BeautifulSoup(texto, "html.parser").get_text()
    texto = html.unescape(texto)
    texto = re.sub(r'\s+', ' ', texto)
    return texto.strip()


# carregar dados
with open('dados/noticias_brutas.json', 'r', encoding='utf-8') as f:
    noticias = json.load(f)


# limpar textos
for noticia in noticias:
    noticia['texto'] = limpar_texto(noticia['texto'])


# salvar resultado
with open('dados/noticias_limpas.json', 'w', encoding='utf-8') as f:
    json.dump(noticias, f, ensure_ascii=False, indent=4)


print("Limpeza concluída!")