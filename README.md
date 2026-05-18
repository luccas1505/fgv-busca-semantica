# Busca Semântica em Notícias Econômicas

Sistema simples de busca semântica que encontra notícias relevantes pelo significado, não por palavras exatas.

---

## Tecnologias utilizadas

- Python 3.8+
- BeautifulSoup4 (limpeza de HTML)
- sentence-transformers (embeddings semânticos)
- scikit-learn (cálculo de similaridade)
- JSON (armazenamento de dados)

---

## Sobre o projeto

O objetivo foi explorar como embeddings podem ajudar a encontrar textos relevantes mesmo quando a consulta não bate literalmente com o conteúdo. O foco é em significado semântico, não em palavras-chave.

---

## Etapa 1 - Limpeza dos dados

Primeiro, os textos brutos das notícias foram tratados para remover:

- Tags HTML
- Entidades HTML (`&ccedil;`, `&eacute;`, etc.)
- Quebras de linha desnecessárias
- Espaços duplicados
- Trechos irrelevantes

Resultado: 20 notícias limpas salvas em `dados/noticias_limpas.json`

---

## Etapa 2 - Geração de embeddings

Cada texto foi transformado em um vetor numérico usando:

`paraphrase-multilingual-MiniLM-L12-v2`

Escolhido por ser multilíngue, leve, rápido e ter boa qualidade para similaridade semântica.

---

## Etapa 3 - Busca semântica

1. Usuário digita uma consulta
2. Consulta vira um embedding
3. Calcula-se similaridade cosseno com todos os documentos
4. Resultados retornam em ordem de relevância

---

## Validação do sistema

### Query 1: "mudanças na taxa de juros"
1. Inadimplência das famílias sobe para 6,3% em julho, aponta BC
   - Score: 0.658 | Data: 2023-08-25
2. Copom mantém Selic em 13,75% ao ano pela quarta reunião consecutiva
   - Score: 0.639 | Data: 2023-08-02
3. Selic deve recuar a 9% até o fim de 2024, projetam economistas
   - Score: 0.633 | Data: 2023-08-15

### Query 2: "mercado de trabalho e desemprego"
1. Desemprego juvenil no Brasil ainda preocupa apesar de melhora geral
   - Score: 0.651 | Data: 2023-08-30
2. Taxa de desemprego cai para 7,9% no segundo trimestre
   - Score: 0.584 | Data: 2023-08-29
3. Balança comercial fecha julho com superávit de R$ 10,3 bilhões
   - Score: 0.422 | Data: 2023-08-07

### Query 3: "inflação e preços ao consumidor"
1. Inflação ao produtor desacelera e pressão sobre preços finais diminui
   - Score: 0.679 | Data: 2023-08-10
2. Selic deve recuar a 9% até o fim de 2024, projetam economistas
   - Score: 0.642 | Data: 2023-08-15
3. Câmbio: real se fortalece com melhora do ambiente externo e fiscal
   - Score: 0.635 | Data: 2023-08-28

---

## Decisões do projeto

O projeto foi desenvolvido utilizando busca semântica em vez de busca por palavras-chave para explorar a capacidade de modelos de embeddings em capturar significado e contexto dos textos.

Escolhi o modelo `paraphrase-multilingual-MiniLM-L12-v2` por ser leve, eficiente e funcionar bem com português.

A similaridade cosseno foi utilizada por ser uma abordagem simples e eficiente para comparar embeddings.

O objetivo principal foi aplicar conceitos de NLP na prática e entender o comportamento de embeddings em um conjunto real de notícias.

---

## Como rodar o projeto

### 1. Instalar dependências
```bash
pip install -r requirements.txt
```

### 2. Limpar os dados
```bash
python limpeza_textos.py
```

### 3. Executar a busca
```bash
python busca_semantica.py
```

---

## Observações

- Sistema baseado em similaridade semântica, não busca por palavras-chave
- Embeddings são gerados na execução
- Funciona bem com consultas em português
- Projeto focado em aprendizado e prática, não em produção

---

Projeto desenvolvido como exercício prático de NLP e busca semântica.