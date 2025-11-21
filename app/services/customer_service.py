from app.models.customer import Customer
from app import db

class CustomerService:
    @staticmethod
    def get_all():
        return Customer.query.all()

    @staticmethod
    def get_by_id(id):
        return Customer.query.get(id)

    @staticmethod
    def create(data):
        c = Customer(**data)
        db.session.add(c)
        db.session.commit()
        return c

    @staticmethod
    def update(id, data):
        c = Customer.query.get(id)
        if not c:
            return None
        for key, value in data.items():
            setattr(c, key, value)
        db.session.commit()
        return c

    @staticmethod
    def delete(id):
        c = Customer.query.get(id)
        if not c:
            return None
        db.session.delete(c)
        db.session.commit()
        return True
