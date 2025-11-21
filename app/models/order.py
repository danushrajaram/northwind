from app import db

class Order(db.Model):
    __tablename__ = "orders"

    order_id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey("customers.customer_id"))
    order_date = db.Column(db.Date)
    ship_city = db.Column(db.String(100))
    total_amount = db.Column(db.Numeric(10, 2))
