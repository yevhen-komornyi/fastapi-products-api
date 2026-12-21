from unittest.mock import Mock

from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "My first FastAPI server"}


def test_get_products(monkeypatch):
    def fake_get_all_products():
        return [
            {"id": 1, "name": "Mouse", "price": 120.0},
            {"id": 2, "name": "Memory Card", "price": 100.0}
        ]

    monkeypatch.setattr("routers.products.get_all_products", fake_get_all_products)
    response = client.get("/products")

    assert response.status_code == 200
    assert response.json() == [
        {"id": 1, "name": "Mouse", "price": 120.0},
        {"id": 2, "name": "Memory Card", "price": 100.0}
    ]


def test_create_product(monkeypatch):
    def fake_create_product_in_db(name, price):
        return {
            "id": 3,
            "name": name,
            "price": price
        }

    monkeypatch.setattr(
        "routers.products.create_product_in_db",
        fake_create_product_in_db
    )

    response = client.post(
        "/products", 
        json={"name": "Keyboard", "price": 250.0}
    )

    assert response.status_code == 201
    assert response.json() == {
            "id": 3,
            "name": "Keyboard",
            "price": 250.0
        }


def test_create_product_invalid_price():
    response = client.post(
        "/products",
        json={"name": "Keyboard", "price": -100}
    )

    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "greater_than"


def test_get_product_not_found(monkeypatch):
    def fake_get_product_by_id(product_id):
        return None

    monkeypatch.setattr(
        "routers.products.get_product_by_id",
        fake_get_product_by_id
    )

    response = client.get("/products/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Product not found"}


def test_get_product_success(monkeypatch):
    def fake_get_product_by_id(product_id):
        return {
            "id": product_id,
            "name": "Monitor",
            "price": 5000.0
        }

    monkeypatch.setattr(
        "routers.products.get_product_by_id",
        fake_get_product_by_id
    )

    response = client.get("/products/5")
    
    assert response.status_code == 200
    assert response.json() == {
        "id": 5,
        "name": "Monitor",
        "price": 5000.0
    }


def test_delete_product_success(monkeypatch):
    def fake_delete_product_in_db(product_id):
        return True

    monkeypatch.setattr(
        "routers.products.delete_product_in_db",
        fake_delete_product_in_db
    )

    response = client.delete("/products/5")

    assert response.status_code == 200
    assert response.json() == {"message": "Product deleted successfully"}


def test_delete_product_not_found(monkeypatch):
    def fake_delete_product_in_db(product_id):
        return False

    monkeypatch.setattr(
        "routers.products.delete_product_in_db",
        fake_delete_product_in_db
    )

    response = client.delete("/products/56")

    assert response.status_code == 404
    assert response.json() == {"detail": "Product not found"}


def test_update_product_price(monkeypatch):
    def fake_update_product_in_db(product_id, name, price):
        return {
            "id": product_id,
            "name": "Monitor",
            "price": price
        }

    monkeypatch.setattr(
        "routers.products.update_product_in_db",
        fake_update_product_in_db
    )

    response = client.patch(
        "/products/5",
        json={"price": 750}
    )

    assert response.status_code == 200 
    assert response.json() == {
        "id": 5,
        "name": "Monitor",
        "price": 750
    }


def test_update_product_null_name():
    response = client.patch(
        "/products/5",
        json={"name": None}
    )

    assert response.status_code == 422
    assert response.json() == {"detail": "Null values are not allowed"}


def test_update_product_not_found(monkeypatch):
    def fake_update_product_in_db(product_id, name, price):
        return None

    monkeypatch.setattr(
        "routers.products.update_product_in_db",
        fake_update_product_in_db
    )

    response = client.patch(
        "/products/999",
        json={"price": 750}
    )

    assert response.status_code == 404
    assert response.json() == {"detail": "Product not found"}