# 🧪 Testing - Testes Automatizados

## Executar Testes

```bash
python3 -m pytest tests/ -v
```

---

## Estrutura de Testes

```python
# tests/test_api.py
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)
```

---

## Exemplos de Testes

### Teste de Saúde
```python
def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
```

### Teste de CRUD
```python
def test_create_product():
    response = client.post("/api/products", json={
        "name": "Test",
        "price": 99.99
    })
    assert response.status_code == 200
    assert response.json()["name"] == "Test"
```

### Teste de Validação
```python
def test_invalid_price():
    response = client.post("/api/products", json={
        "name": "Test",
        "price": -100
    })
    assert response.status_code == 422
```

---

## Próximos Testes para Adicionar

- [ ] Testes de estoque
- [ ] Testes de pedidos
- [ ] Testes de WhatsApp
- [ ] Testes de filtros
- [ ] Testes de paginação

---

Próximo: [15-DOCKER.md](15-DOCKER.md)
