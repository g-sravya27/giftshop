from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

# Fake product data
products = [
    {"id": 1, "name": "Teddy Bear", "price": 500},
    {"id": 2, "name": "Chocolate Box", "price": 300},
    {"id": 3, "name": "Greeting Card", "price": 100},
]

cart = []

@app.route("/")
def index():
    return render_template("index.html", products=products)

@app.route("/product/<int:product_id>")
def product(product_id):
    item = next((p for p in products if p["id"] == product_id), None)
    return render_template("product.html", product=item)

@app.route("/add_to_cart/<int:product_id>")
def add_to_cart(product_id):
    item = next((p for p in products if p["id"] == product_id), None)
    if item:
        cart.append(item)
    return redirect(url_for("cart_view"))

@app.route("/cart")
def cart_view():
    total = sum(item["price"] for item in cart)
    return render_template("cart.html", cart=cart, total=total)

@app.route("/checkout")
def checkout():
    return render_template("checkout.html", total=sum(item["price"] for item in cart))

# Example of "JavaScript in app.py"
@app.route("/api/cart")
def api_cart():
    return jsonify(cart)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
