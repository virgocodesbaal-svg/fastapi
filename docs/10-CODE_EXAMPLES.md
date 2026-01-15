# 💻 Code Examples - Exemplos de Código

## Exemplos de Uso da API

### 1️⃣ Criar Produto

#### Com cURL
```bash
curl -X POST http://localhost:8000/api/products \
  -H "Content-Type: application/json" \
  -d '{
    "name": "iPhone 15 Pro",
    "description": "Smartphone Apple de alta performance",
    "price": 5999.99,
    "category": "Eletrônicos",
    "stock": 15,
    "image_url": "https://example.com/iphone.jpg",
    "is_active": true
  }'
```

#### Com Python requests
```python
import requests

url = "http://localhost:8000/api/products"
product_data = {
    "name": "iPhone 15 Pro",
    "description": "Smartphone Apple",
    "price": 5999.99,
    "category": "Eletrônicos",
    "stock": 15
}

response = requests.post(url, json=product_data)
print(response.json())  # {"id": 1, "name": "iPhone 15 Pro", ...}
```

#### Com JavaScript fetch
```javascript
const url = 'http://localhost:8000/api/products';
const productData = {
    name: 'iPhone 15 Pro',
    description: 'Smartphone Apple',
    price: 5999.99,
    category: 'Eletrônicos',
    stock: 15
};

fetch(url, {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json'
    },
    body: JSON.stringify(productData)
})
.then(response => response.json())
.then(data => console.log(data));
```

---

### 2️⃣ Listar Produtos com Filtro

#### Com cURL
```bash
# Listar todos
curl http://localhost:8000/api/products

# Por categoria
curl http://localhost:8000/api/products?category=Eletrônicos

# Buscar por nome
curl http://localhost:8000/api/products?search=iPhone

# Com paginação
curl http://localhost:8000/api/products?skip=0&limit=10
```

#### Com Python
```python
import requests

# Listar todos
response = requests.get('http://localhost:8000/api/products')
products = response.json()

# Por categoria
response = requests.get('http://localhost:8000/api/products',
    params={'category': 'Eletrônicos'})

# Com busca
response = requests.get('http://localhost:8000/api/products',
    params={'search': 'iPhone'})

print(products)
```

---

### 3️⃣ Criar Pedido

#### Com cURL
```bash
curl -X POST http://localhost:8000/api/orders \
  -H "Content-Type: application/json" \
  -d '{
    "customer_name": "João Silva",
    "customer_phone": "11987654321",
    "customer_email": "joao@example.com",
    "payment_method": "credit_card",
    "delivery_address": "Rua das Flores, 123, São Paulo - SP",
    "notes": "Entregar após 18h",
    "items": [
      {
        "product_id": 1,
        "quantity": 2
      },
      {
        "product_id": 3,
        "quantity": 1
      }
    ]
  }'
```

#### Com Python
```python
import requests

order_data = {
    "customer_name": "João Silva",
    "customer_phone": "11987654321",
    "customer_email": "joao@example.com",
    "delivery_address": "Rua das Flores, 123",
    "items": [
        {"product_id": 1, "quantity": 2},
        {"product_id": 3, "quantity": 1}
    ]
}

response = requests.post('http://localhost:8000/api/orders',
    json=order_data)

order = response.json()
print(f"Pedido #{order['id']} criado!")
print(f"Total: R$ {order['total_amount']}")
```

---

### 4️⃣ Gerar Link WhatsApp

#### Com cURL
```bash
curl http://localhost:8000/api/orders/1/whatsapp
```

#### Com Python
```python
import requests
import webbrowser

response = requests.get('http://localhost:8000/api/orders/1/whatsapp')
data = response.json()

# Copiar link
whatsapp_link = data['whatsapp_link']
print(f"Link: {whatsapp_link}")

# Abrir no navegador
webbrowser.open(whatsapp_link)
```

---

## Exemplos de Código Backend

### Serviço: Criar Pedido

```python
# app/services/order_service.py
from sqlalchemy.orm import Session
from app.models.product import Order, OrderItem
from app.schemas.order import OrderCreate

class OrderService:
    @staticmethod
    def create_order(db: Session, order: OrderCreate) -> Order:
        """Cria um novo pedido com validação de estoque."""
        
        # Validar estoque para todos os itens
        for item in order.items:
            product = db.query(Product).filter(
                Product.id == item.product_id
            ).first()
            
            if not product or product.stock < item.quantity:
                return None  # Sem estoque
        
        # Criar pedido
        db_order = Order(
            customer_name=order.customer_name,
            customer_phone=order.customer_phone,
            status="pending"
        )
        
        total_amount = 0.0
        
        # Adicionar itens
        for item in order.items:
            product = db.query(Product).filter(
                Product.id == item.product_id
            ).first()
            
            subtotal = product.price * item.quantity
            
            order_item = OrderItem(
                product_id=item.product_id,
                quantity=item.quantity,
                unit_price=product.price,
                subtotal=subtotal
            )
            
            db_order.items.append(order_item)
            
            # Reduzir estoque
            product.stock -= item.quantity
            db.add(product)
            
            total_amount += subtotal
        
        db_order.total_amount = total_amount
        db.add(db_order)
        db.commit()
        db.refresh(db_order)
        
        return db_order
```

---

### Rota: Criar Produto

```python
# app/routes/products.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.product import ProductCreate, ProductResponse
from app.services.product_service import ProductService

router = APIRouter(prefix="/api/products", tags=["Products"])

@router.post("/", response_model=ProductResponse)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    """Cria um novo produto."""
    try:
        db_product = ProductService.create_product(db, product)
        return db_product
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
```

---

### Model: Produto

```python
# app/models/product.py
from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime

class Product(Base):
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, index=True, nullable=False)
    description = Column(String(1000))
    price = Column(Float, nullable=False)
    category = Column(String(100), index=True)
    stock = Column(Integer, default=0)
    image_url = Column(String(500))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    order_items = relationship("OrderItem", back_populates="product")
```

---

### Schema: Validação

```python
# app/schemas/product.py
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    price: float = Field(..., gt=0)
    category: Optional[str] = None
    stock: int = Field(default=0, ge=0)
    
class ProductResponse(BaseModel):
    id: int
    name: str
    price: float
    stock: int
    created_at: datetime
    
    class Config:
        from_attributes = True
```

---

### Integração WhatsApp

```python
# app/utils/whatsapp.py
from urllib.parse import quote

class WhatsAppService:
    @staticmethod
    def generate_whatsapp_link(phone_number: str, message: str) -> str:
        """Gera link para enviar mensagem via WhatsApp."""
        
        # Limpar telefone
        clean_phone = "".join(filter(str.isdigit, phone_number))
        
        # Adicionar código do país (Brasil)
        if not clean_phone.startswith("55"):
            clean_phone = f"55{clean_phone}"
        
        # Codificar mensagem
        encoded_message = quote(message)
        
        # Gerar link
        return f"https://wa.me/{clean_phone}?text={encoded_message}"
```

---

## Exemplos de Testes

### Teste de Criar Produto

```python
# tests/test_products.py
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_product():
    """Testa criação de produto."""
    response = client.post("/api/products", json={
        "name": "Test Product",
        "price": 99.99,
        "stock": 10
    })
    
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test Product"
    assert data["price"] == 99.99
```

### Teste de Criar Pedido

```python
def test_create_order():
    """Testa criação de pedido."""
    response = client.post("/api/orders", json={
        "customer_name": "Test User",
        "customer_phone": "11987654321",
        "items": [{"product_id": 1, "quantity": 2}]
    })
    
    assert response.status_code == 200
    data = response.json()
    assert data["customer_name"] == "Test User"
    assert data["status"] == "pending"
```

---

## Exemplos de Configuração

### Variáveis de Ambiente

```bash
# .env
DATABASE_URL=sqlite:///./ecommerce.db
DEBUG=True
API_KEY=sua-chave-secreta
```

### Uso em Código

```python
# app/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    debug: bool = False
    api_key: str = ""
    
    class Config:
        env_file = ".env"

settings = Settings()
```

---

## Exemplos de Queries SQL

### Produtos por Categoria

```python
products = db.query(Product).filter(
    Product.category == "Eletrônicos"
).all()
```

### Pedidos Recentes

```python
orders = db.query(Order).order_by(
    Order.created_at.desc()
).limit(10).all()
```

### Itens de um Pedido

```python
items = db.query(OrderItem).filter(
    OrderItem.order_id == order_id
).all()
```

---

Próximo: [11-WHATSAPP_INTEGRATION.md](11-WHATSAPP_INTEGRATION.md)
