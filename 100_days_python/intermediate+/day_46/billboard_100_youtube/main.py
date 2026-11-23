import requests
from bs4 import BeautifulSoup
from ytmusicapi import YTMusic

date = input("Qual ano que você quer ver o top 100 do Billboard? Escreva nesse formato YYYY-MM-DD:")

URL = "https://www.billboard.com/charts/hot-100/" + date

header = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:131.0) Gecko/20100101 Firefox/131.0"}

response = requests.get(url=URL, headers=header)

soup = BeautifulSoup(response.text,"html.parser")
song_names_spans = soup.select("li ul li h3")
song_names = [song.getText().strip() for song in song_names_spans]

# print(song_names)

yt = YTMusic("browser.json")

# playlists = yt.get_library_playlists()
# print(f"Found {len(playlists)} playlists in your library")

PLAYLIST_NAME = f"{date} Billboard 100"

playlist_id = None
playlists = yt.get_library_playlists(limit=100)

for p in playlists:
    if p["title"] == PLAYLIST_NAME:
        playlist_id = p["playlist_Id"]
        break

if playlist_id:
    print("This playlist already exists.")
else:
    playlist_id = yt.create_playlist(
        PLAYLIST_NAME,
        f"Playlist with the hottest songs from {date}",
        privacy_status="PRIVATE"
    )

print(f"Created playlist: {PLAYLIST_NAME}")

for song in song_names:
    try:
        search_results = yt.search(song, filter="songs", limit=1)
        yt.add_playlist_items(playlist_id, [search_results[0]["videoId"]])

    except Exception as e:  # noqa: BLE001
        print(f"Skipped: {song} | Reason {e}")

