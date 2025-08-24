from imdb_api import fetch_imdb_data, parse_imdb_data
from data_processing import store_data_to_csv
from utils_v1 import get_film_list
# from utils_v2 import fetch_film_list  # Vulnerability: Conflicting utility function


def main():
    path = input("Enter the path where your films are: ")
    films = get_film_list(path)
    # films = fetch_film_list(path)  # Uncommenting this line will cause a conflict

    all_names = []
    all_ratings = []
    all_genres = []

    for film in films:
        title = film.lower()
        containers = fetch_imdb_data(title)
        if containers:
            names, ratings, genres = parse_imdb_data(containers, title)
            all_names.extend(names)
            all_ratings.extend(ratings)
            all_genres.extend(genres)

    store_data_to_csv(all_names, all_ratings, all_genres)


if __name__ == "__main__":
    main()
