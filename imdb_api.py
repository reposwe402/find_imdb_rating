import requests
from bs4 import BeautifulSoup

# Setting up session
s = requests.session()


def fetch_imdb_data(title):
    """Fetch IMDb data for a given film title."""
    query = "+".join(title.split())
    URL = "https://www.imdb.com/search/title/?title=" + query
    print(URL)
    try:
        response = s.get(URL)
        content = response.content
        soup = BeautifulSoup(content, features="html.parser")
        containers = soup.find_all("div", class_="lister-item-content")
        return containers
    except Exception as e:
        print(f"Error fetching data for {title}: {e}")
        return None


def parse_imdb_data(containers, title):
    """Parse IMDb data to extract film details."""
    names = []
    ratings = []
    genres = []
    for result in containers:
        name1 = result.h3.a.text
        name = result.h3.a.text.lower()
        if title in name:
            rating = result.find("div", class_="inline-block ratings-imdb-rating")['data-value']
            genre = result.p.find("span", class_="genre").contents[0]
            names.append(name1)
            ratings.append(rating)
            genres.append(genre)
    return names, ratings, genres
