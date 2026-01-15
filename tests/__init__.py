"""
Testes para a API de Produtos
"""
import pytest
from fastapi.testclient import TestClient
from main import app
from app.database import SessionLocal

client = TestClient(app)


def test_root():
    """Testa o endpoint raiz"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["name"] == "E-Commerce API"


def test_health_check():
    """Testa o health check"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_product():
    """Testa criação de produto"""
    product_data = {
        "name": "Teste Produto",
        "description": "Produto para teste",
        "price": 99.99,
        "category": "Teste",
        "stock": 5,
    }
    response = client.post("/api/products", json=product_data)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Teste Produto"
    assert data["price"] == 99.99


def test_list_products():
    """Testa listagem de produtos"""
    response = client.get("/api/products")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_categories():
    """Testa obtenção de categorias"""
    response = client.get("/api/products/categories/list")
    assert response.status_code == 200
    assert "categories" in response.json()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
