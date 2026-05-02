import pandas as pd

data = pd.read_csv("data.csv")

def recommend(genre):
    result = data[data['genre'].str.lower() == genre.lower()]
    return result['title'].tolist()