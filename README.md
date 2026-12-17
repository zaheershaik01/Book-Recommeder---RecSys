# Basic Book Recommendation System

This beginner project has exactly six genres:

1. Love/Romance
2. History
3. Sci-fi
4. Crime/Horror
5. Self-improvement/Productivity
6. Holy Books

The program shows one quoted example title from each genre. Choose a number from 1 to 6 and press Enter. It then prints similar books from that genre, with each recommended title in double quotes.

## Run the project

Open PowerShell or a terminal in this folder. Install the required libraries once:

```powershell
python -m pip install -r requirements.txt
```

Then start the program:

```powershell
python book_recommender.py
```

The menu will look like this:

```text
1. "Dear Zahira, With Love"
2. "India After Gandhi"
3. "Dune"
4. "And Then There Were None"
5. "Atomic Habits"
6. "The Noble Quran"

Your choice (1-6):
```

The recommendations are shown in a short list, for example: `"The Power of Habit" by Charles Duhigg (45.1% match)`.

## How recommendations are made

1. `books.csv` contains the title, author, one of the six genres, and a short description for each book.
2. The program finds the chosen book and its genre.
3. TF-IDF turns the book descriptions into weighted word values.
4. Cosine similarity compares the chosen book with other books in the same genre.
5. The program prints up to five closest matches. It does not suggest books from the other genres.

For example, if you choose *India After Gandhi*, recommendations come only from **History**. If you choose *Atomic Habits*, recommendations come only from **Self-improvement/Productivity**.

Similarity is based on the short text descriptions, so it is a simple learning example rather than a promise that you will enjoy every suggestion. It does not learn from ratings or from other readers.

## Project files

```text
1. book_recommender/
├── book_recommender.py   # Shows the six choices and ranks same-genre books
├── books.csv             # Book catalogue using exactly six genre labels
├── requirements.txt      # Python libraries needed to run the project
└── README.md             # Setup and workflow guide
```

To add another book, add a row to `books.csv` and use one of these exact genre labels: `Love/Romance`, `History`, `Sci-fi`, `Crime/Horror`, `Self-improvement/Productivity`, or `Holy Books`.
