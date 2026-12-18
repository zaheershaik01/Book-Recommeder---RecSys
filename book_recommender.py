"""A beginner-friendly book recommender with six fixed genres."""

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


BOOKS_FILE = Path(__file__).with_name("books.csv")

GENRE_CHOICES = [
    ("Love/Romance", "Dear Zahira, With Love"),
    ("History", "India After Gandhi"),
    ("Sci-fi", "Dune"),
    ("Crime/Horror", "And Then There Were None"),
    ("Self-improvement/Productivity", "Atomic Habits"),
    ("Holy Books", "The Noble Quran"),
]

ALLOWED_GENRES = {genre for genre, _ in GENRE_CHOICES}


def load_books():
    """Read the catalogue and prepare one text field for each book."""
    books = pd.read_csv(BOOKS_FILE)

    found_genres = set(books["genre"].dropna())
    unexpected_genres = found_genres - ALLOWED_GENRES
    missing_genres = ALLOWED_GENRES - found_genres
    if unexpected_genres or missing_genres:
        raise ValueError(
            "books.csv must use exactly these six genres: "
            + ", ".join(genre for genre, _ in GENRE_CHOICES)
        )

    books["features"] = (
        books["genre"].fillna("").astype(str)
        + " "
        + books["description"].fillna("").astype(str)
    )
    return books


def recommend_books(books, starting_title, top_n=5):
    """Recommend similar books from the starting book's genre only."""
    title_to_index = {
        title.strip().casefold(): index
        for index, title in enumerate(books["title"].astype(str))
    }
    starting_key = starting_title.strip().casefold()
    if starting_key not in title_to_index:
        return None, None

    starting_index = title_to_index[starting_key]
    starting_genre = books.iloc[starting_index]["genre"]

    same_genre = books["genre"] == starting_genre
    candidate_indices = books.index[same_genre].to_numpy()
    candidate_indices = candidate_indices[candidate_indices != starting_index]
    if len(candidate_indices) == 0:
        return books.iloc[[]][["title", "author", "genre"]], starting_genre

    vectorizer = TfidfVectorizer(stop_words="english")
    book_vectors = vectorizer.fit_transform(books["features"])

    scores = cosine_similarity(
        book_vectors[starting_index], book_vectors[candidate_indices]
    ).flatten()

    number_to_return = min(max(top_n, 0), len(candidate_indices))
    best_positions = np.argsort(scores)[::-1][:number_to_return]
    best_indices = candidate_indices[best_positions]

    recommendations = books.iloc[best_indices][["title", "author", "genre"]].copy()
    recommendations["similarity"] = scores[best_positions]
    return recommendations, starting_genre


def get_selected_title(answer):
    """Accept either a menu number or one of the six displayed titles."""
    choice = answer.strip().strip('"').strip()

    if choice.isdigit():
        option_number = int(choice)
        if 1 <= option_number <= len(GENRE_CHOICES):
            return GENRE_CHOICES[option_number - 1][1]
        return None

    for _, title in GENRE_CHOICES:
        if choice.casefold() == title.casefold():
            return title
    return None


def main():
    """Show the six choices and print same-genre recommendations."""
    books = load_books()

    for number, (_, title) in enumerate(GENRE_CHOICES, start=1):
        print(f'{number}. "{title}"')

    answer = input("\nYour choice (1-6): ")
    starting_title = get_selected_title(answer)
    if starting_title is None:
        print("Please choose a number from 1 to 6 or type one of the displayed titles.")
        return

    recommendations, _ = recommend_books(books, starting_title)
    if recommendations is None:
        print("The selected book is not in books.csv.")
        return

    if recommendations.empty:
        print("No recommendations found.")
        return

    for _, book in recommendations.iterrows():
        percent = book["similarity"] * 100
        print(f'- "{book["title"]}" by {book["author"]} ({percent:.1f}% match)')


if __name__ == "__main__":
    main()
