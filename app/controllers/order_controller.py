from flask import Blueprint, request, jsonify
from app.services.order_service import OrderService

order_bp = Blueprint("orders", __name__)

@order_bp.get("/")
def all_orders():
    orders = OrderService.get_all()
    return jsonify([{
        "id": o.order_id,
        "customer_id": o.customer_id,
        "date": str(o.order_date),
        "ship_city": o.ship_city,
        "total_amount": str(o.total_amount)
    } for o in orders])

@order_bp.get("/<int:id>")
def get_order(id):
    o = OrderService.get_by_id(id)
    if not o:
        return jsonify({"error": "Order not found"}), 404
    return jsonify({
        "id": o.order_id,
        "customer_id": o.customer_id,
        "order_date": str(o.order_date),
        "ship_city": o.ship_city,
        "total_amount": str(o.total_amount)
    })

@order_bp.post("/")
def create_order():
    data = request.json
    o = OrderService.create(data)
    return jsonify({"message": "Order created", "id": o.order_id}), 201

@order_bp.put("/<int:id>")
def update_order(id):
    o = OrderService.update(id, request.json)
    if not o:
        return jsonify({"error": "Order not found"}), 404
    return jsonify({"message": "Order updated"})

@order_bp.delete("/<int:id>")
def delete_order(id):
    result = OrderService.delete(id)
    if not result:
        return jsonify({"error": "Order not found"}), 404
    return jsonify({"message": "Order deleted"})
