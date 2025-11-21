from flask import Blueprint, request, jsonify
from app.services.product_service import ProductService

product_bp = Blueprint("products", __name__)

@product_bp.get("/")
def all_products():
    products = ProductService.get_all()
    return jsonify([{
        "id": p.product_id,
        "name": p.product_name,
        "price": str(p.unit_price),
        "stock": p.units_in_stock
    } for p in products])

@product_bp.get("/<int:id>")
def get_product(id):
    p = ProductService.get_by_id(id)
    if not p:
        return jsonify({"error": "Product not found"}), 404
    return jsonify({
        "id": p.product_id,
        "name": p.product_name,
        "price": str(p.unit_price),
        "units_in_stock": p.units_in_stock
    })

@product_bp.post("/")
def create_product():
    data = request.json
    p = ProductService.create(data)
    return jsonify({"message": "Product created", "id": p.product_id}), 201

@product_bp.put("/<int:id>")
def update_product(id):
    p = ProductService.update(id, request.json)
    if not p:
        return jsonify({"error": "Product not found"}), 404
    return jsonify({"message": "Product updated"})

@product_bp.delete("/<int:id>")
def delete_product(id):
    result = ProductService.delete(id)
    if not result:
        return jsonify({"error": "Product not found"}), 404
    return jsonify({"message": "Product deleted"})
