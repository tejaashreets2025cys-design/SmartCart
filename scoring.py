import pandas as pd

def recommend_products(category, budget, rating):

    data = pd.read_csv("products.csv")

    # strict filtering
    filtered = data[
        (data["category"].str.lower() == category.lower()) &
        (data["price"] <= budget) &
        (data["rating"] >= rating)
    ]

    if filtered.empty:
        return None, None

    # avoid pandas warning
    filtered = filtered.copy()

    # scoring formula
    filtered["score"] = (filtered["rating"] * 2) - (filtered["price"] / 1000)

    # sort best first
    filtered = filtered.sort_values(by="score", ascending=False)

    # best match
    best_match = filtered.iloc[0]

    # next 5 recommendations
    recommendations = filtered.iloc[1:6]

    return best_match, recommendations