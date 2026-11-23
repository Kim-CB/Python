import requests
from bs4 import BeautifulSoup

URL = "https://www.empireonline.com/movies/features/best-movies-2/"

# Write your code below this line 👇

response = requests.get(URL)
soup = BeautifulSoup(response.text, "html.parser")

movies = []

rows = soup.find_all("span", class_="content-module-scss-module__RI8h6a__content")

for row in rows:
    movie_tag = row.select_one("strong")
    
    if movie_tag:
        movie_name = movie_tag.text.strip()
        
        movies.append({
            "name": movie_name
        })


print(movies)