from app.models.product import Product
from app import db

class ProductService:
    @staticmethod
    def get_all():
        return Product.query.all()

    @staticmethod
    def get_by_id(id):
        return Product.query.get(id)

    @staticmethod
    def create(data):
        p = Product(**data)
        db.session.add(p)
        db.session.commit()
        return p

    @staticmethod
    def update(id, data):
        p = Product.query.get(id)
        if not p:
            return None
        for key, value in data.items():
            setattr(p, key, value)
        db.session.commit()
        return p

    @staticmethod
    def delete(id):
        p = Product.query.get(id)
        if not p:
            return None
        db.session.delete(p)
        db.session.commit()
        return True
