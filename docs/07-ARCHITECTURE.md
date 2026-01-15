# 🏗️ Architecture - Arquitetura do Sistema

## Padrão de Design

O projeto segue o padrão **Layered Architecture** com separação clara de responsabilidades.

---

## 📐 Arquitetura em Camadas

```
┌─────────────────────────────────────┐
│         CLIENT (HTTP)                │
│  Browser / Mobile / API Client      │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│      PRESENTATION LAYER              │
│  • Routes/Endpoints                  │
│  • Request/Response Handling          │
│  • CORS, Error Handling              │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│     BUSINESS LOGIC LAYER             │
│  • Services                          │
│  • Validations                       │
│  • Business Rules                    │
│  • Stock Management                  │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│       DATA ACCESS LAYER              │
│  • Models (SQLAlchemy)               │
│  • ORM Operations                    │
│  • Database Queries                  │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│    DATABASE LAYER                    │
│  • SQLite                            │
│  • Tables & Relationships            │
│  • Data Persistence                  │
└─────────────────────────────────────┘
```

---

## 📁 Estrutura de Pastas

```
app/
├── models/              # 🗄️ Camada de Dados
│   ├── product.py      # Product, Order, OrderItem
│   └── __init__.py
│
├── schemas/            # ✔️ Validação de Dados
│   ├── product.py      # ProductCreate, ProductResponse
│   ├── order.py        # OrderCreate, OrderResponse
│   └── __init__.py
│
├── routes/             # 🌐 Endpoints da API
│   ├── products.py     # GET, POST, PUT, DELETE /api/products
│   ├── orders.py       # GET, POST, PUT /api/orders
│   └── __init__.py
│
├── services/           # 💼 Lógica de Negócio
│   ├── product_service.py  # ProductService
│   ├── order_service.py    # OrderService
│   └── __init__.py
│
├── utils/              # 🔧 Utilitários
│   ├── whatsapp.py     # WhatsAppService
│   └── __init__.py
│
├── database.py         # 🔌 Configuração do BD
└── __init__.py
```

---

## 🔄 Fluxo de Requisição

### Exemplo: Criar um Pedido

```
1. Cliente envia POST /api/orders
   └─ Payload: {customer_name, items, ...}
   
2. FastAPI recebe em routes/orders.py
   └─ Função: create_order()
   
3. Valida com schema (OrderCreate)
   └─ Pydantic valida tipos e ranges
   
4. Chama OrderService.create_order()
   └─ Valida estoque
   └─ Calcula totais
   └─ Prepara dados
   
5. Service chama modelos via SQLAlchemy
   └─ db.query(Product).filter(...)
   └─ db.add(order)
   └─ db.commit()
   
6. Banco de dados persiste dados
   └─ INSERT INTO orders
   └─ INSERT INTO order_items
   
7. Retorna resposta ao cliente
   └─ HTTP 200
   └─ JSON: {id, customer_name, items, ...}
```

---

## 🎭 Padrões Utilizados

### 1. **Service Layer**
Toda lógica de negócio fica em `services/`
```python
class OrderService:
    def create_order(db, order):
        # Validação de estoque
        # Cálculo de totais
        # Persistência
```

### 2. **Dependency Injection**
FastAPI injeta dependências automaticamente
```python
def create_order(db: Session = Depends(get_db)):
    # db é injetado automaticamente
```

### 3. **Schema Validation**
Pydantic valida entrada/saída
```python
class OrderCreate(BaseModel):
    customer_name: str
    items: List[OrderItemCreate]
```

### 4. **Repository Pattern**
Acesso a dados via SQLAlchemy
```python
db.query(Product).filter(Product.id == id)
```

---

## 🔌 Componentes Principais

### Routes (Endpoints)
```python
@router.post("/api/orders")
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    # Chamada a service
    result = OrderService.create_order(db, order)
    # Retorna resposta
    return result
```

### Services (Lógica)
```python
class OrderService:
    @staticmethod
    def create_order(db: Session, order: OrderCreate):
        # Validação
        if not ProductService.check_stock(db, product_id, qty):
            return None
        
        # Processamento
        db_order = Order(...)
        db.add(db_order)
        db.commit()
        
        # Retorno
        return db_order
```

### Models (Banco)
```python
class Order(Base):
    __tablename__ = "orders"
    
    id = Column(Integer, primary_key=True)
    customer_name = Column(String(255), nullable=False)
    items = relationship("OrderItem", cascade="all, delete-orphan")
```

### Schemas (Validação)
```python
class OrderCreate(BaseModel):
    customer_name: str = Field(..., min_length=1, max_length=255)
    customer_phone: str = Field(..., min_length=10, max_length=20)
    items: List[OrderItemCreate]
```

---

## 📊 Fluxo de Dados

```
Request JSON
    ↓
Pydantic Schema (Validação)
    ↓
Service (Lógica de Negócio)
    ↓
SQLAlchemy Model (ORM)
    ↓
SQLite Database
    ↓
Model → Response Schema
    ↓
Response JSON
```

---

## 🔐 Segurança

### Validação em Múltiplas Camadas

```
1. Schema (Tipo, tamanho, range)
2. Service (Regras de negócio, estoque)
3. Database (Constraints, Foreign Keys)
```

### Exemplo: Criar Pedido
```
1. OrderCreate schema valida:
   - customer_name: string, 1-255 chars
   - items: list, mínimo 1

2. OrderService valida:
   - Produto existe?
   - Estoque suficiente?
   
3. Database garante:
   - Foreign Key válida
   - Dados consistentes
```

---

## 🔄 Transações

Todas as operações críticas usam transações:

```python
def create_order(db, order):
    try:
        db.add(db_order)
        db.commit()  # ✅ Sucesso
        db.refresh(db_order)
        return db_order
    except Exception:
        db.rollback()  # ❌ Desfaz tudo
        return None
```

---

## 📈 Performance

### Índices
```
products.category
products.name (único)
orders.status
orders.customer_phone
```

### Lazy Loading
Relacionamentos carregados sob demanda

### Connection Pooling
SQLAlchemy gerencia pool de conexões

---

## 🧪 Testabilidade

### Separação de Responsabilidades
Cada camada testável independentemente

### Exemplo: Testar OrderService
```python
def test_create_order():
    # Mock database
    mock_db = MagicMock()
    
    # Testar service
    result = OrderService.create_order(mock_db, order_data)
    
    # Verificar
    assert result.id == 1
    assert result.status == "pending"
```

---

## 🔌 Integração

### WhatsApp
```
OrderService → WhatsAppService → Link WhatsApp
```

### Email (Futuro)
```
OrderService → EmailService → Envio de email
```

### Pagamento (Futuro)
```
OrderService → PaymentService → Gateway
```

---

## 📚 Design Principles

✅ **Single Responsibility** - Cada classe uma responsabilidade  
✅ **Open/Closed** - Aberto para extensão, fechado para modificação  
✅ **Liskov Substitution** - Substituição sem quebras  
✅ **Interface Segregation** - Interfaces específicas  
✅ **Dependency Inversion** - Depender de abstrações  

---

## 🚀 Escalabilidade

### Pronto para:
- ✅ Adicionar novos endpoints
- ✅ Integrar APIs externas
- ✅ Mudar banco de dados (PostgreSQL)
- ✅ Adicionar autenticação
- ✅ Implementar cache

---

Próximo: [08-DEVELOPMENT.md](08-DEVELOPMENT.md)
