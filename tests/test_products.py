def test_get_customers(client, mocker):
    mocker.patch(
        "app.services.customer_service.CustomerService.get_all",
        return_value=[]
    )
    res = client.get("/customers/")
    assert res.status_code == 200


def test_get_customer_by_id(client, mocker):
    mocker.patch(
        "app.services.customer_service.CustomerService.get_by_id",
        return_value={}
    )
    res = client.get("/customers/1")
    assert res.status_code in (200, 404)


def test_create_customer(client, mocker):
    mocker.patch(
        "app.services.customer_service.CustomerService.create",
        return_value=type("obj", (), {"customer_id": 10})
    )
    res = client.post("/customers/", json={"company_name": "Test"})
    assert res.status_code == 201
