def test_get_orders(client, mocker):
    mocker.patch(
        "app.services.order_service.OrderService.get_all",
        return_value=[]
    )
    res = client.get("/orders/")
    assert res.status_code == 200


def test_get_order_by_id(client, mocker):
    mocker.patch(
        "app.services.order_service.OrderService.get_by_id",
        return_value={}
    )
    res = client.get("/orders/1")
    assert res.status_code in (200, 404)


def test_create_order(client, mocker):
    mocker.patch(
        "app.services.order_service.OrderService.create",
        return_value=type("obj", (), {"order_id": 100})
    )
    res = client.post("/orders/", json={"customer_id": 1})
    assert res.status_code == 201
