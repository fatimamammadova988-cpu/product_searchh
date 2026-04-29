from flask import Flask, render_template, request
from database import create_table, insert_sample_data, get_categories, get_brands, add_product, delete_product
from search import search_products, get_statistics

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    categories = get_categories()
    brands = get_brands()
    results = []
    filters = {}

    if request.method == "POST":
        filters["category"]    = request.form.get("category") or None
        filters["brand"]       = request.form.get("brand") or None
        filters["min_price"]   = float(request.form.get("min_price") or 0) or None
        filters["max_price"]   = float(request.form.get("max_price") or 0) or None
        filters["min_rating"]  = float(request.form.get("min_rating") or 0) or None
        filters["color"]       = request.form.get("color") or None
        filters["max_weight"]  = float(request.form.get("max_weight") or 0) or None
        filters["keyword"]     = request.form.get("keyword") or None
        filters["in_stock_only"] = "in_stock_only" in request.form

        results = search_products(**filters)

    return render_template("index.html",
                           categories=categories,
                           brands=brands,
                           results=results,
                           filters=filters)

@app.route("/add", methods=["POST"])
def add():
    add_product(
        request.form["name"],
        request.form["category"],
        request.form["brand"],
        float(request.form["price"]),
        float(request.form["rating"]),
        1 if "in_stock" in request.form else 0,
        request.form.get("color") or None,
        float(request.form.get("weight") or 0) or None
    )
    return index()

@app.route("/delete/<int:product_id>")
def delete(product_id):
    delete_product(product_id)
    return index()

if __name__ == "__main__":
    create_table()
    insert_sample_data()
    app.run(debug=True)