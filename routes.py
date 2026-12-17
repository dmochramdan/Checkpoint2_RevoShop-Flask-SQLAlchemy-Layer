from flask import jsonify, request
from app import app, db
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError
from models import User, Product
from werkzeug.security import generate_password_hash

@app.route("/products", methods=["GET"])
def get_products():
    products = Product.query.all()
    return jsonify([product.to_dict() for product in products]), 200


@app.route("/products/<uuid:product_id>", methods=["GET"])
def get_product(product_id):
    product = db.session.get(Product, product_id)

    if product is None:
        return jsonify({"error": "Product not found"}), 404

    return jsonify(product.to_dict()), 200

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


