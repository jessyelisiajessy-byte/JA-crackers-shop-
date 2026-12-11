from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

products = [
    {"id": 1, "name": "Gold Sparklers", "description": "Beautiful sparkling crackers for celebrations.", "price": 120, "stock": 20, "category": "Sparklers", "discount": 10, "emoji": "✨"},
    {"id": 2, "name": "Flower Pots", "description": "Colourful fountain-style fireworks.", "price": 250, "stock": 15, "category": "Flower Pots", "discount": 15, "emoji": "🎆"},
    {"id": 3, "name": "Ground Chakkars", "description": "Spinning ground fireworks.", "price": 180, "stock": 12, "category": "Chakkars", "discount": 10, "emoji": "🌀"},
    {"id": 4, "name": "Rocket Pack", "description": "A colourful celebration pack.", "price": 350, "stock": 8, "category": "Rockets", "discount": 20, "emoji": "🚀"},
    {"id": 5, "name": "Family Combo Pack", "description": "A special festive combo collection.", "price": 999, "stock": 10, "category": "Combo Packs", "discount": 15, "emoji": "🎁"},
    {"id": 6, "name": "Festival Gift Box", "description": "A festive gift collection.", "price": 799, "stock": 5, "category": "Gift Boxes", "discount": 10, "emoji": "🎊"}
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/products")
def get_products():
    return jsonify(products)

@app.route("/api/orders", methods=["POST"])
def place_order():
    data = request.get_json(silent=True) or {}
    cart = data.get("cart", [])

    if not isinstance(cart, list) or not cart:
        return jsonify({"message": "Your cart is empty!"}), 400

    checked_items = []
    total = 0

    for item in cart:
        if not isinstance(item, dict):
            return jsonify({"message": "Invalid cart item."}), 400
        product = next((p for p in products if p["id"] == item.get("id")), None)
        quantity = item.get("quantity")

        if product is None or type(quantity) is not int or quantity < 1:
            return jsonify({"message": "Invalid product or quantity."}), 400
        if quantity > product["stock"]:
            return jsonify({"message": f"Insufficient stock for {product['name']}."}), 400

        unit_price = product["price"] * (1 - product["discount"] / 100)
        total += unit_price * quantity
        checked_items.append((product, quantity))

    for product, quantity in checked_items:
        product["stock"] -= quantity

    return jsonify({
        "message": "Order accepted for demo purposes!",
        "total": round(total, 2),
        "items": [{"name": p["name"], "quantity": q} for p, q in checked_items]
    })

if __name__ == "__main__":
    app.run(debug=True)
