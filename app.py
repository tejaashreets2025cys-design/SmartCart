from flask import Flask, render_template, request
from scoring import recommend_products

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    best_match = None
    recommendations = None

    if request.method == "POST":

        category = request.form["category"]
        budget = int(request.form["budget"])
        rating = float(request.form["rating"])

        best_match, recommendations = recommend_products(category, budget, rating)

    return render_template(
        "index.html",
        best_match=best_match,
        recommendations=recommendations
    )


if __name__ == "__main__":
    app.run(debug=True)