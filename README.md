# Beginner-Friendly Book Recommendation System

This project is a small introduction to **recommendation systems**: software that suggests items a user may find useful or interesting.

The repository contains a catalogue of 62 books grouped into six broad genres. It is designed to demonstrate how a recommendation algorithm can compare book descriptions and rank similar books.

## Why recommendation systems are useful

People often have too many choices to examine every option. A recommendation system narrows those choices by predicting which items are likely to be relevant.

Common recommendation approaches include:

- **Content-based filtering**: compares the features of an item, such as a book's genre or description.
- **Collaborative filtering**: learns from patterns in the behaviour of many users, such as ratings or reading history.
- **Hybrid systems**: combine content and user behaviour.

This project uses content-based filtering. It recommends books that are textually similar to a selected book and restricts recommendations to the same genre.

## The dataset

`books.csv` has one row per book and four columns:

| Column | Meaning |
| --- | --- |
| `title` | The name of the book |
| `author` | The author of the book |
| `genre` | The category used to filter recommendations |
| `description` | Short text describing the subject or story |

The catalogue contains:

| Genre | Number of books |
| --- | --- |
| Love/Romance | 10 |
| History | 11 |
| Sci-fi | 8 |
| Crime/Horror | 17 |
| Self-improvement/Productivity | 11 |
| Holy Books | 5 |

An example row looks like this:

```csv
"Pride and Prejudice",Jane Austen,Love/Romance,"Elizabeth Bennet navigates family first impressions class personal growth and romance."
```

## How a recommendation can be calculated

The theoretical workflow is:

1. **Load the catalogue.**
   The program reads `books.csv` into a table.

2. **Choose one book and its genre.**
   For example, *India After Gandhi* belongs to the History genre.

3. **Keep only books from that genre.**
   This prevents a history book from being mixed with a romance or science-fiction book.

4. **Convert descriptions into numbers.**
   TF-IDF turns the text into a set of weighted numeric values. TF-IDF stands for **term frequency-inverse document frequency**.

   - **Term frequency** gives importance to a word that appears frequently in a description.
   - **Inverse document frequency** reduces the importance of common words that appear in many descriptions.

   Words such as *the* and *and* therefore have less value than meaningful words such as *history*, *empire*, or *science*.

5. **Measure similarity.**
   Cosine similarity measures the angle between two TF-IDF vectors. It produces a value from `0` to `1`:

   - A value close to `1` means the descriptions are very similar.
   - A value close to `0` means the descriptions are not very similar.

   The project can express this value as a percentage, so a score of `0.45` would be shown as approximately `45%`.

6. **Rank and return recommendations.**
   The system places the closest matches first and returns a small number of recommendations.

For example:

```text
Selected book: India After Gandhi
Genre filter: History
Recommended by description similarity:
1. A detailed history book with related political and societal themes
2. Another history book with shared historical themes
```

## Example of a simple implementation

A Python implementation would normally use Pandas to load the CSV, scikit-learn to create TF-IDF vectors and calculate cosine similarity, and NumPy or Pandas to rank the results.

The conceptual scikit-learn workflow is:

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

vectorizer = TfidfVectorizer(stop_words="english")
tfidf_matrix = vectorizer.fit_transform(book_descriptions)
similarity_matrix = cosine_similarity(tfidf_matrix)
```

This repository currently contains the dataset and Python dependencies, but it does not include a runnable `book_recommender.py` file. A beginner implementation can add that script to present the six genres, receive a user choice, and display the closest recommendations.

## Project files

```text
.
├── books.csv         # Book catalogue
├── requirements.txt  # Required Python packages
└── README.md         # Project explanation
```

## Install the dependencies

Use Python 3 and a terminal opened in the repository folder.

```bash
python -m pip install -r requirements.txt
```

The requirements are:

- **Pandas** for reading and filtering tabular CSV data.
- **scikit-learn** for TF-IDF text conversion and cosine similarity.

## Adding a book

Add a row to `books.csv` using the existing column order:

```csv
"Example Title",Example Author,History,"A short plain-text description of the book."
```

Use one of the exact genre labels currently used in the dataset:

- `Love/Romance`
- `History`
- `Sci-fi`
- `Crime/Horror`
- `Self-improvement/Productivity`
- `Holy Books`

A consistent genre label is important because the recommendation program filters the catalogue using an exact match.

## Limitations

This is a learning project, not a complete production recommendation system.

- Recommendations depend only on short written descriptions.
- The algorithm does not use user ratings or reading history.
- The genre filter can miss a good book that belongs to more than one genre.
- A high similarity score means that texts share similar words, not necessarily that a reader will enjoy the book.
- The catalogue is small, so repeated words and a limited vocabulary can affect the results.
- The system does not learn or improve automatically from future user feedback.

These limitations are normal for a first recommendation system. Future versions could add ratings, user profiles, genre tags, feedback, and collaborative filtering.
