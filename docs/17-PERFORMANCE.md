# ⚡ Performance - Otimização

## Índices de Banco

```python
# app/models/product.py
class Product(Base):
    category = Column(String(100), index=True)  # Índice
    name = Column(String(255), unique=True, index=True)  # Índice único

class Order(Base):
    status = Column(String(50), index=True)  # Índice
```

---

## Eager Loading

```python
# ❌ Ruim - N+1 queries
orders = db.query(Order).all()
for order in orders:
    print(order.items)

# ✅ Bom - 1 query
from sqlalchemy.orm import joinedload
orders = db.query(Order).options(
    joinedload(Order.items)
).all()
```

---

## Paginação

```python
# Ao invés de trazer tudo
@router.get("/api/products")
def list_products(skip: int = 0, limit: int = 10):
    return db.query(Product).offset(skip).limit(limit).all()
```

---

## Cache (Futuro)

```python
from functools import lru_cache

@lru_cache(maxsize=128)
def get_categories(db: Session):
    return db.query(Product.category).distinct().all()
```

---

## Monitoramento

```bash
# Ver memória/CPU
htop

# Ver requests
curl -v http://localhost:8000/health
```

---

Próximo: [18-SECURITY.md](18-SECURITY.md)
