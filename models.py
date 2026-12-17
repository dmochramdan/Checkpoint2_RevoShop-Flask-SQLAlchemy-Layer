from app import db
class User(db.Model):
    __tablename__ = "users"
    id = db.Column(db.UUID, primary_key=True, server_default=db.text("gen_random_uuid()"))
    username = db.Column(db.String(80), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(255), nullable=False, unique=True)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, server_default=db.text("NOW()"))
    role = db.Column(db.String(50), nullable=False, server_default="user")
    def to_dict(self):
        return {
            "id": str(self.id),
            "name": self.name,
            "username": self.username,
            "email": self.email,
            "created_at": self.created_at.isoformat(),
            "role": self.role
        }

class Category(db.Model):
    __tablename__ = "categories"
    id = db.Column(db.UUID, primary_key=True, server_default=db.text("gen_random_uuid()"))
    name = db.Column(db.String(100), nullable=False, unique=True)

class Product(db.Model):

    __tablename__ = "products"

    id = db.Column( db.UUID,primary_key=True,server_default=db.text("gen_random_uuid()"))

    category_id = db.Column( db.UUID,db.ForeignKey("categories.id",name="fk_products_category", ondelete="RESTRICT"),nullable=False)

    sku = db.Column(db.String(20),nullable=False)

    name = db.Column( db.String(100),nullable=False)

    price = db.Column(db.Numeric(12, 2),nullable=False)

    stock = db.Column( db.Integer,nullable=False,server_default="0")

  
    __table_args__ = (
        db.CheckConstraint("price > 0",name="products_valid_price"),)
    
    def to_dict(self):
        return {
            "id": str(self.id),
            "category_id": str(self.category_id),
            "sku": self.sku,
            "name": self.name,
            "price": float(self.price),
            "stock": self.stock,
        }

class Order(db.Model):

    __tablename__ = "orders"

    id = db.Column(db.UUID, primary_key=True,server_default=db.text("gen_random_uuid()"))

    user_id = db.Column(db.UUID,db.ForeignKey("users.id", name="fk_orders_user", ondelete="RESTRICT"),nullable=False)

    order_code = db.Column(db.String(20),nullable=False,unique=True)

    status = db.Column(db.String(20), nullable=False, server_default="Pending")

    created_at = db.Column(db.DateTime(timezone=True),nullable=False,server_default=db.text("NOW()") )

    # Many to Many Relationship
    products = db.relationship("Product", secondary="order_items", backref="orders", viewonly=True)
  
    __table_args__ = (
        db.CheckConstraint("status IN ('Pending', 'Completed', 'Canceled')",name="order_valid_status"),)

  


order_items = db.Table(
    "order_items",

    db.Column("id",db.UUID,primary_key=True,server_default=db.text("gen_random_uuid()")),

    db.Column("order_id",db.UUID,db.ForeignKey("orders.id", name="fk_order_items_order", ondelete="CASCADE"),nullable=False),

    db.Column("product_id",db.UUID,db.ForeignKey("products.id", name="fk_order_items_product", ondelete="RESTRICT"),nullable=False),

    db.Column("quantity",db.Integer,nullable=False,server_default="1"),

    db.Column( "unit_price",db.Numeric(12, 2),nullable=False),

    db.CheckConstraint("quantity > 0",name="order_items_valid_quantity"),

    db.CheckConstraint("unit_price > 0", name="order_item_valid_price"))




