import os

# This is a slightly modified version of utils_v1.py

def fetch_film_list(path):
    """Get a list of films from the specified directory, without extensions."""
    films = []
    filmswe = os.listdir(path)
    for film in filmswe:
        films.append(os.path.splitext(film)[0])
    return films
