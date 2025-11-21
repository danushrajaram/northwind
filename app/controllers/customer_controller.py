from flask import Blueprint, request, jsonify
from app.services.customer_service import CustomerService
from app.models.order import Order

customer_bp = Blueprint("customers", __name__)

@customer_bp.get("/")
def all_customers():
    customers = CustomerService.get_all()
    return jsonify([
        {
            "id": c.customer_id,
            "company_name": c.company_name,
            "contact_name": c.contact_name,   # FIXED
            "city": c.city
        }
        for c in customers
    ])

@customer_bp.get("/<int:id>")
def get_customer(id):
    c = CustomerService.get_by_id(id)
    if not c:
        return jsonify({"error": "Not found"}), 404
    return jsonify({
        "id": c.customer_id,
        "company_name": c.company_name,
        "contact_name": c.contact_name,     # FIXED
        "city": c.city                      # ADDED
    })

@customer_bp.post("/")
def create_customer():
    data = request.json
    c = CustomerService.create(data)
    return jsonify({"message": "Customer created", "id": c.customer_id}), 201

@customer_bp.put("/<int:id>")
def update_customer(id):
    c = CustomerService.update(id, request.json)
    if not c:
        return jsonify({"error": "Customer not found"}), 404
    return jsonify({"message": "Customer updated"})

@customer_bp.delete("/<int:id>")
def delete_customer(id):
    result = CustomerService.delete(id)
    if not result:
        return jsonify({"error": "Customer not found"}), 404
    return jsonify({"message": "Customer deleted"})

@customer_bp.get("/<int:id>/orders")
def order_history(id):
    orders = Order.query.filter_by(customer_id=id).all()
    return jsonify([
        {
            "order_id": o.order_id,
            "total": str(o.total_amount),
            "date": str(o.order_date)
        }
        for o in orders
    ])
