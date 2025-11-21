from app import db

class Customer(db.Model):
    __tablename__ = "customers"

    customer_id = db.Column(db.Integer, primary_key=True)
    company_name = db.Column(db.String(100))
    contact_name = db.Column(db.String(100))
    address = db.Column(db.String(150))
    city = db.Column(db.String(100))
    country = db.Column(db.String(100))
    phone = db.Column(db.String(20))
