from flask import jsonify
from app import app, db
from sqlalchemy import text

products = [
    {"id": 1, "name": "Laptop ASUS", "price": 8500000},
    {"id": 2, "name": "Mechanical Keyboard", "price": 750000},
    {"id": 3, "name": "Wireless Mouse", "price": 350000},
    {"id": 4, "name": "Cargo Pants", "price": 450000},
    {"id": 5, "name": "Graphics T-Shirt", "price": 250000},
    {"id": 6, "name": "Work Jacket", "price": 850000},
    {"id": 7, "name": "Backpack", "price": 650000},
    {"id": 8, "name": "Digital Watch", "price": 550000},
    {"id": 9, "name": "Desk Lamp", "price": 275000},
    {"id": 10, "name": "Office Chair", "price": 1500000}
]


@app.route("/products", methods=["GET"])
def get_products():
    return jsonify(products), 200

@app.route("/products/<int:product_id>", methods=["GET"])
def get_product(product_id):

    for product in products:
        if product["id"] == product_id:
            return jsonify(product), 200


    return jsonify({"error": "Product not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)

# GET - Test koneksi database
@app.route("/database", methods=["GET"])
def database_connection():

    result = db.session.execute(
    text("SELECT current_database()"))

    return jsonify({
        "status" : "connected",
        "database": result.scalar()
    }), 200


