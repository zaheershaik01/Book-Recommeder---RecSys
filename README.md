# E-commerce Recommendation System — Intermediate Project

This project recommends products from synthetic customer behavior. It combines **Item-Based Collaborative Filtering** and **Matrix Factorization with TruncatedSVD**.

## Run the project

Open a terminal in this folder and install the libraries:

```powershell
python -m pip install -r requirements.txt
```

Create the repeatable sample dataset:

```powershell
python generate_data.py
```

Run the recommender:

```powershell
python ecommerce_recommender.py
```

The program prints offline evaluation scores, then asks for a customer ID such as `C001`. Press Enter to use the first customer in the data.

## What is in the sample data?

The generator creates:

- 180 synthetic customers.
- 48 products across Electronics, Books, Home & Kitchen, Sports & Outdoors, Beauty & Personal Care, and Fashion.
- 2,488 synthetic customer interaction events.

Each event is one of four actions: `view`, `wishlist`, `add_to_cart`, or `purchase`. The recommender assigns example weights of 1, 3, 4, and 5 to those actions. These weights are easy to change in `ecommerce_recommender.py`.

## Simple workflow

1. **Record behavior.** `interactions.csv` says which customer interacted with which product, what action they took, and when.
2. **Build a user–item matrix.** Rows are customers, columns are products, and each cell contains the customer's total action weight for that product. For example, a wishlist (3) and purchase (5) for one product add up to 8.
3. **Find similar products.** Item-Based CF compares product columns using cosine similarity. If customers often interact with both a keyboard and a monitor, those products become similar.
4. **Find hidden patterns.** TruncatedSVD reduces the matrix to a smaller set of preference patterns. For example, it can learn that some customers often interact with programming books and computer accessories.
5. **Combine the scores.** Scores are scaled to the same range, then combined as 60% Item-CF and 40% SVD.
6. **Recommend unseen products.** Products the customer already interacted with are removed; the highest hybrid scores are shown.
7. **Measure quality.** The program holds out each customer's latest two interactions, recommends from the earlier interactions, and compares the recommendations with the held-out products.

## Evaluation metrics

- **Precision@K:** Of the first K recommendations, what fraction appeared in the customer's held-out interactions?
- **Recall@K:** Of the customer's held-out products, what fraction appeared in the first K recommendations?
- **HitRate@K:** What fraction of customers received at least one held-out product in their first K recommendations?

The program reports all three metrics for Item-CF, SVD, and the hybrid. These are offline scores on synthetic data, not a measure of real store performance.

## Project structure

```text
intermediate_ecommerce_recommender/
├── data/
│   ├── customers.csv       # Synthetic customer IDs, regions, and signup dates
│   ├── products.csv        # Product catalogue with categories and prices
│   └── interactions.csv    # Synthetic views, wishlists, carts, and purchases
├── ecommerce_recommender.py # CF models, hybrid ranking, evaluation, and demo
├── generate_data.py         # Recreates the sample CSV files with a fixed seed
├── requirements.txt         # NumPy, Pandas, SciPy, and Scikit-learn
└── README.md                # Setup and workflow guide
```

The interaction data is synthetic and contains no real customer information. You can change the sample catalog and generator in `generate_data.py` to explore different products or behavior patterns.
