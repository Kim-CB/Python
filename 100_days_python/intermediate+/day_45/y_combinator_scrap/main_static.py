import requests
from bs4 import BeautifulSoup

response = requests.get("https://news.ycombinator.com/news")
soup = BeautifulSoup(response.text, "html.parser")
articles = []

rows = soup.find_all("tr", class_="athing")

for row in rows:
    # Achando o link e o nome do artigo
    article_link_tag = row.select_one("span.titleline > a")
    article_name = article_link_tag.text
    article_link = article_link_tag["href"]

    # Achando a pontuação do artigo
    next_row = row.find_next_sibling("tr")
    score_tag = next_row.select_one("span.score")

    # Se a pontuação não existir, definimos como None
    score = score_tag.text.split()[0] if score_tag else None

    # Dando Append na informação do artigo
    articles.append({
        "name": article_name,
        "link": article_link,
        "score": score
    })

sorted_articles = sorted(articles, key=lambda x: int(x["score"]) if x["score"] is not None else 0, reverse=True)

print(sorted_articles[0:9])