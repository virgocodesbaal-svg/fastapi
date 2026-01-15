# 📂 Project Structure - Estrutura do Projeto

## Visão Geral da Estrutura

```
fastapi/
├── 📖 Documentação
├── 🚀 Arquivos de Inicialização
├── 📦 Código da Aplicação (app/)
├── 🧪 Testes (tests/)
├── 🐳 Containerização
└── ⚙️ Configuração
```

---

## Estrutura Completa

```
fastapi/
│
├── 📚 Documentação
│   └── docs/
│       ├── INDEX.md
│       ├── 01-GETTING_STARTED.md
│       ├── 02-INSTALLATION.md
│       └── ... (22 arquivos)
│
├── 🚀 Raiz do Projeto
│   ├── main.py                 # Aplicação FastAPI
│   ├── seed.py                 # Script de seed
│   ├── requirements.txt         # Dependências
│   ├── .gitignore             # Git config
│   ├── start.sh               # Script bash
│   ├── Dockerfile             # Docker
│   └── docker-compose.yml     # Docker Compose
│
├── 📦 app/ (Código Principal)
│   │
│   ├── __init__.py            # Package init
│   ├── database.py            # Config BD
│   │
│   ├── models/                # 🗄️ Banco de Dados
│   │   ├── __init__.py
│   │   ├── product.py         # Product, Order, OrderItem
│   │   └── order.py           # (symlink/vazio)
│   │
│   ├── schemas/               # ✔️ Validação
│   │   ├── __init__.py
│   │   ├── product.py         # ProductCreate, ProductResponse
│   │   └── order.py           # OrderCreate, OrderResponse
│   │
│   ├── routes/                # 🌐 Endpoints
│   │   ├── __init__.py
│   │   ├── products.py        # GET/POST/PUT/DELETE /api/products
│   │   └── orders.py          # GET/POST /api/orders
│   │
│   ├── services/              # 💼 Lógica
│   │   ├── __init__.py
│   │   ├── product_service.py # ProductService
│   │   └── order_service.py   # OrderService
│   │
│   └── utils/                 # 🔧 Utilitários
│       ├── __init__.py
│       └── whatsapp.py        # WhatsAppService
│
├── 🧪 tests/                  # Testes
│   ├── __init__.py
│   └── test_api.py            # Testes básicos
│
├── 💾 Banco de Dados
│   └── ecommerce.db           # SQLite (gerado)
│
└── 📝 Configuração
    └── pytest.ini             # Config pytest
```

---

## 📁 Descrição de Cada Diretório

### `docs/` - Documentação
```
22 arquivos markdown com documentação completa
- Guides (Getting Started, Installation)
- API Reference (Overview, Endpoints)
- Technical (Architecture, Database)
- Advanced (Testing, Deployment, Security)
```

### `app/` - Código Principal
```
Estrutura em camadas:
- models/     → ORM (SQLAlchemy)
- schemas/    → Validação (Pydantic)
- routes/     → Endpoints (FastAPI)
- services/   → Lógica (Business)
- utils/      → Helpers (Utilities)
- database.py → Configuração
```

### `tests/` - Testes
```
- test_api.py → Testes da API
Usar pytest para rodar
```

---

## 📝 Arquivo: main.py

```python
# Aplicação FastAPI principal
- Inicializa FastAPI
- Configura CORS
- Registra routers
- Define endpoints raiz
- Health check
```

**Localização**: `/home/baal/Documents/projetos/fastapi/main.py`

---

## 💾 Arquivo: seed.py

```python
# Script para popular banco com dados de teste
- Cria 8 produtos
- Cria 1 pedido exemplo
- Popula relacionamentos
```

**Uso**:
```bash
python3 seed.py
```

---

## 📋 Arquivo: requirements.txt

```
FastAPI 0.104.1
Uvicorn 0.24.0
SQLAlchemy 2.0.23
Pydantic 2.5.0
Pydantic-settings 2.1.0
Python-multipart 0.0.6
```

**Uso**:
```bash
pip install -r requirements.txt
```

---

## 🐳 Arquivos Docker

### `Dockerfile`
```dockerfile
Containeriza a aplicação
- Base: Python 3.12-slim
- Instala dependências
- Expõe porta 8000
```

### `docker-compose.yml`
```yaml
Orquestra container
- Service: api
- Porta: 8000
- Volume: banco de dados
```

**Uso**:
```bash
docker-compose up
```

---

## 🔄 Fluxo de Importação

### Exemplo: Criar Pedido

```python
# main.py
app.include_router(orders_router)  # Importa router

# app/routes/orders.py
from app.services.order_service import OrderService  # Importa service
from app.schemas.order import OrderCreate            # Importa schema

@router.post("/api/orders")
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    return OrderService.create_order(db, order)  # Usa service

# app/services/order_service.py
from app.models.product import Order  # Importa model
from app.services.product_service import ProductService

class OrderService:
    def create_order(db, order):
        # Valida estoque usando ProductService
        ProductService.check_stock(db, product_id, qty)
        
        # Cria pedido no banco
        db_order = Order(...)
        db.add(db_order)
        db.commit()
        return db_order
```

---

## 📂 Padrão de Nomes

### Diretórios
- Singular: `models/`, `schemas/`, `routes/`, `services/`, `utils/`
- Plural: `tests/`, `docs/`

### Arquivos Python
- snake_case: `product_service.py`, `order_service.py`
- Classes: PascalCase: `ProductService`, `Product`
- Funções: snake_case: `create_product()`, `get_order()`

### Rotas
- `/api/products` - Produto
- `/api/orders` - Pedido
- `/api/orders/{id}/whatsapp` - WhatsApp

---

## 🔌 Dependências Entre Camadas

```
Routes → Services → Models → Database
↓         ↓           ↓
Schemas   Schemas     -
```

### Regra: Nunca para trás
```
❌ Models não devem importar Routes
❌ Services não devem importar Routes
✅ Routes podem importar Services
✅ Services podem importar Models
```

---

## 📊 Estatísticas

```
Total de arquivos: 33
├── Python: 24
├── Markdown: 6
├── Outros: 3

Linhas de código: ~1500
├── app/: ~800
├── docs/: ~3000
└── tests/: ~50

Rotas: 19
├── /api/products: 6
└── /api/orders: 13
```

---

## 🚀 Adicionando Novo Recurso

Ao adicionar um novo recurso (ex: cupons):

```
1. Criar modelo
   app/models/cupom.py

2. Criar schema
   app/schemas/cupom.py

3. Criar service
   app/services/cupom_service.py

4. Criar routes
   app/routes/cupoms.py

5. Registrar em main.py
   app.include_router(cupoms_router)

6. Criar testes
   tests/test_cupoms.py

7. Documentar
   docs/recurso-cupons.md
```

---

## 💡 Convenções do Projeto

### Importações
```python
# ✅ Bom
from app.services.product_service import ProductService
from app.models.product import Product

# ❌ Evitar
from app.services import *
import app
```

### Organização de Código
```python
# ✅ Bom
class OrderService:
    """Service para gerenciar pedidos."""
    
    @staticmethod
    def create_order(db: Session, order: OrderCreate) -> Order:
        """Cria um novo pedido."""
        # Código
        return db_order

# ❌ Evitar
class OrderService:
    def create_order(self, db, order):
        # Sem docstring
        # Sem type hints
        pass
```

---

## 📖 Leitura Recomendada

1. [07-ARCHITECTURE.md](07-ARCHITECTURE.md) - Para entender fluxo
2. [08-DEVELOPMENT.md](08-DEVELOPMENT.md) - Para começar a desenvolver
3. [09-PROJECT_STRUCTURE.md](09-PROJECT_STRUCTURE.md) - Este arquivo

---

Próximo: [10-CODE_EXAMPLES.md](10-CODE_EXAMPLES.md)
