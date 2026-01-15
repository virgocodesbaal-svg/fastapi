# ✔️ Validation - Sistema de Validação

## Visão Geral

Validação em **3 camadas**:
1. **Schema** (Pydantic)
2. **Service** (Lógica)
3. **Database** (Constraints)

---

## 🔍 Camada 1: Schema (Pydantic)

### Validação Automática

```python
# app/schemas/product.py
from pydantic import BaseModel, Field

class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    price: float = Field(..., gt=0)  # > 0
    stock: int = Field(default=0, ge=0)  # >= 0
```

### Tipos Suportados

| Tipo | Exemplo |
|------|---------|
| str | `"iPhone 15"` |
| int | `10` |
| float | `99.99` |
| bool | `true` |
| List | `[1, 2, 3]` |
| Optional | `None` ou valor |
| datetime | `"2026-01-14T10:30:00"` |

### Exemplos de Validação

```python
class ProductCreate(BaseModel):
    # Texto com tamanho
    name: str = Field(..., min_length=1, max_length=255)
    
    # Número positivo
    price: float = Field(..., gt=0)
    
    # Email
    email: str = Field(..., regex=r'^[\w\.-]+@[\w\.-]+\.\w+$')
    
    # Opcionais
    description: Optional[str] = None
    
    # Padrão
    is_active: bool = True
```

---

## 💼 Camada 2: Service (Lógica de Negócio)

### Validação de Estoque

```python
# app/services/order_service.py
class OrderService:
    @staticmethod
    def create_order(db: Session, order: OrderCreate) -> Optional[Order]:
        """Cria pedido com validação de estoque."""
        
        # Validar cada item
        for item in order.items:
            if not ProductService.check_stock(db, item.product_id, item.quantity):
                return None  # Falha na validação
        
        # Processar pedido
        db_order = Order(...)
        return db_order
```

### Validação de Quantidade

```python
def check_stock(db: Session, product_id: int, quantity: int) -> bool:
    """Verifica se há estoque suficiente."""
    
    # Validar quantidade
    if quantity <= 0:
        raise ValueError("Quantidade deve ser > 0")
    
    # Buscar produto
    product = db.query(Product).filter(Product.id == product_id).first()
    
    # Validar estoque
    if not product or product.stock < quantity:
        return False
    
    return True
```

### Validação de Cliente

```python
def validate_customer(customer_phone: str) -> bool:
    """Valida número de telefone."""
    
    # Aceitar apenas números
    import re
    pattern = r'^\d{10,20}$'
    
    if not re.match(pattern, customer_phone):
        raise ValueError("Telefone inválido")
    
    return True
```

---

## 🗄️ Camada 3: Database (Constraints)

### Constraints SQLAlchemy

```python
# app/models/product.py
class Product(Base):
    __tablename__ = "products"
    
    # Único
    name = Column(String(255), unique=True, nullable=False)
    
    # Não nulo
    price = Column(Float, nullable=False)
    
    # Foreign key (integridade referencial)
    
class OrderItem(Base):
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
```

### Check Constraints

```python
# Adicionar validações no banco
class Product(Base):
    price = Column(Float, nullable=False)
    stock = Column(Integer, CheckConstraint('stock >= 0'))
```

---

## ⚡ Validação Automática do Pydantic

### Antes (Sem validação)
```python
# ❌ Ruim - sem validação
def create_product(name, price):
    # Pode receber qualquer coisa
    pass

create_product(None, -100)  # Valores inválidos
```

### Depois (Com Pydantic)
```python
# ✅ Bom - com validação
class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1)
    price: float = Field(..., gt=0)

@router.post("/api/products")
def create_product(product: ProductCreate):
    # Automáticamente validado
    return product

# Erro se enviado:
# {"name": "", "price": -100}
```

---

## 📋 Validadores Customizados

### Exemplo: Validar CPF

```python
from pydantic import BaseModel, field_validator

class Customer(BaseModel):
    name: str
    cpf: str
    
    @field_validator('cpf')
    @classmethod
    def validate_cpf(cls, v):
        # Validar CPF
        if len(v) != 11:
            raise ValueError('CPF deve ter 11 dígitos')
        
        if not v.isdigit():
            raise ValueError('CPF deve conter apenas números')
        
        return v
```

### Exemplo: Validar Email

```python
from pydantic import EmailStr

class User(BaseModel):
    email: EmailStr  # Valida automaticamente
    name: str
```

---

## 🔐 Validações Implementadas

### Produto

| Campo | Validação |
|-------|-----------|
| name | Único, 1-255 caracteres |
| price | > 0 |
| stock | >= 0 |
| category | String |
| is_active | Boolean |

### Pedido

| Campo | Validação |
|-------|-----------|
| customer_name | 1-255 caracteres |
| customer_phone | 10-20 caracteres |
| items | Mínimo 1 item |
| status | Enum (pending, confirmed, etc) |

### Item do Pedido

| Campo | Validação |
|-------|-----------|
| product_id | Existe no banco |
| quantity | > 0 |
| unit_price | > 0 |

---

## 🚨 Mensagens de Erro

### Erro de Validação Schema

```json
{
  "detail": [
    {
      "loc": ["body", "name"],
      "msg": "ensure this value has at least 1 characters",
      "type": "value_error.string.too_short"
    }
  ]
}
```

### Erro de Validação Service

```json
{
  "detail": "Produto não encontrado"
}
```

### Erro de Validação Database

```json
{
  "detail": "UNIQUE constraint failed: products.name"
}
```

---

## 🧪 Testando Validação

### Teste: Produto Inválido

```python
def test_invalid_product():
    response = client.post("/api/products", json={
        "name": "",  # Nome vazio - FALHA
        "price": -100  # Preço negativo - FALHA
    })
    
    assert response.status_code == 422  # Unprocessable Entity
```

### Teste: Pedido sem Itens

```python
def test_order_no_items():
    response = client.post("/api/orders", json={
        "customer_name": "João",
        "customer_phone": "11987654321",
        "items": []  # Sem itens - FALHA
    })
    
    assert response.status_code == 422
```

### Teste: Sem Estoque

```python
def test_order_no_stock():
    # Produto com 5 itens em estoque
    
    # Tentar comprar 10
    response = client.post("/api/orders", json={
        "customer_name": "João",
        "customer_phone": "11987654321",
        "items": [{"product_id": 1, "quantity": 10}]
    })
    
    assert response.status_code == 400  # Bad Request
```

---

## 📊 Pipeline de Validação

```
Requisição
    ↓
1. FastAPI parse JSON
    ↓
2. Pydantic schema validation
    ↓ (Erro → 422)
3. Service business logic
    ↓ (Erro → 400)
4. Database constraints
    ↓ (Erro → 500)
5. Resposta
```

---

## 🔄 Best Practices

### ✅ Fazer

```python
# Type hints sempre
def create_product(product: ProductCreate) -> Product:
    pass

# Validação em schema
class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1)

# Mensagens claras
raise HTTPException(
    status_code=400,
    detail="Estoque insuficiente para este produto"
)
```

### ❌ Evitar

```python
# Sem type hints
def create_product(product):
    pass

# Validação manual
if not product.name:
    # Bad
    pass

# Mensagens genéricas
raise HTTPException(status_code=500, detail="Erro")
```

---

Próximo: [13-ERROR_HANDLING.md](13-ERROR_HANDLING.md)
