import pandas as pd


def store_data_to_csv(names, ratings, genres, filename='film_ratings.csv'):
    """Store film data into a CSV file."""
    df = pd.DataFrame({'Film Name': names, 'Rating': ratings, 'Genre': genres})
    df.to_csv(filename, index=False, encoding='utf-8')
    print(f"Data stored in {filename}")
