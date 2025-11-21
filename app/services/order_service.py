from app.models.order import Order
from app import db

class OrderService:
    @staticmethod
    def get_all():
        return Order.query.all()

    @staticmethod
    def get_by_id(id):
        return Order.query.get(id)

    @staticmethod
    def create(data):
        o = Order(**data)
        db.session.add(o)
        db.session.commit()
        return o

    @staticmethod
    def update(id, data):
        o = Order.query.get(id)
        if not o:
            return None
        for key, value in data.items():
            setattr(o, key, value)
        db.session.commit()
        return o

    @staticmethod
    def delete(id):
        o = Order.query.get(id)
        if not o:
            return None
        db.session.delete(o)
        db.session.commit()
        return True
