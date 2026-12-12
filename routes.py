from flask import jsonify, request
from app import app, db
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError
from models import User
from werkzeug.security import generate_password_hash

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


# POST - Register a new user
@app.route("/users/register", methods=["POST"])
def register_user():


    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not all(
        data.get(field)
        for field in ["name", "username", "email", "password"]):
        return jsonify({
            "error": "name, username, email, and password are required"}), 400

    user = User(
        name=data["name"],
        username=data["username"],
        email=data["email"],
        password_hash=generate_password_hash(data["password"]))
    try:
        db.session.add(user)
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({"error": "Email already registered"}), 409

    return jsonify(user.to_dict()), 201


if __name__ == "__main__":
    app.run(debug=True)



# GET - Test koneksi database
@app.route("/database", methods=["GET"])
def database_connection():

    result = db.session.execute(
    text("SELECT current_database()"))

    return jsonify({
        "status" : "connected",
        "database": result.scalar()}), 200

@app.route("/users/<uuid:user_id>", methods=["GET"])
def get_user(user_id):


    user = db.session.get(User, user_id)

    
    if user is None:
        return jsonify({
            "error": "User not found"}), 404

    return jsonify(user.to_dict()), 200


