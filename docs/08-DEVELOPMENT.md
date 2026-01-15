# 🛠️ Development - Guia de Desenvolvimento

## Setup de Desenvolvimento

### Pré-requisitos
- Python 3.9+
- Git
- Editor de código (VSCode, PyCharm)
- Postman ou Insomnia (opcional)

---

## 🚀 Iniciar Desenvolvimento

### 1. Clone o projeto
```bash
cd /home/baal/Documents/projetos/fastapi
```

### 2. Crie e ative venv
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instale dependências
```bash
pip install -r requirements.txt
```

### 4. Configure banco de dados
```bash
python3 seed.py
```

### 5. Inicie servidor em modo de desenvolvimento
```bash
python3 -m uvicorn main:app --reload --port 8000
```

---

## 📝 Adicionando um Novo Endpoint

### Exemplo: Criar endpoint para cupons

#### 1. Crie o modelo (`app/models/cupom.py`)
```python
from sqlalchemy import Column, Integer, String, Float

class Cupom(Base):
    __tablename__ = "cupons"
    
    id = Column(Integer, primary_key=True)
    code = Column(String(50), unique=True)
    discount_percent = Column(Float)
    is_active = Column(Boolean, default=True)
```

#### 2. Crie o schema (`app/schemas/cupom.py`)
```python
from pydantic import BaseModel

class CupomCreate(BaseModel):
    code: str
    discount_percent: float

class CupomResponse(BaseModel):
    id: int
    code: str
    discount_percent: float
```

#### 3. Crie o service (`app/services/cupom_service.py`)
```python
class CupomService:
    @staticmethod
    def get_cupom(db: Session, code: str):
        return db.query(Cupom).filter(Cupom.code == code).first()
```

#### 4. Crie o route (`app/routes/cupoms.py`)
```python
@router.post("/api/cupoms")
def create_cupom(cupom: CupomCreate, db: Session = Depends(get_db)):
    return CupomService.create_cupom(db, cupom)
```

#### 5. Registre em `main.py`
```python
from app.routes import cupoms_router
app.include_router(cupoms_router)
```

---

## 🧪 Desenvolvendo com Hot Reload

O servidor usa `--reload` para recarregar automaticamente:

```bash
python3 -m uvicorn main:app --reload --port 8000
```

Isso permite:
- Editar código
- Salvar arquivo
- Servidor recarrega automaticamente
- Testar mudanças imediatamente

---

## 🐛 Debugging

### Com Print
```python
def create_order(db, order):
    print(f"Criando pedido para: {order.customer_name}")
    # ... resto do código
```

### Com Logging
```python
import logging

logger = logging.getLogger(__name__)

def create_order(db, order):
    logger.info(f"Criando pedido para: {order.customer_name}")
```

### Com Debugger
```python
import pdb

def create_order(db, order):
    pdb.set_trace()  # Pausa aqui
    # ... resto do código
```

---

## 📝 Boas Práticas

### 1. Type Hints
```python
def create_product(db: Session, product: ProductCreate) -> Product:
    # Sempre use type hints
```

### 2. Docstrings
```python
def create_product(db: Session, product: ProductCreate) -> Product:
    """Cria um novo produto no banco de dados.
    
    Args:
        db: Sessão de banco de dados
        product: Dados do produto
        
    Returns:
        Product: Produto criado
    """
```

### 3. Error Handling
```python
def create_product(db: Session, product: ProductCreate) -> Product:
    try:
        db_product = Product(**product.dict())
        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        return db_product
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))
```

### 4. Validação
```python
def check_stock(product_id: int, quantity: int):
    if quantity <= 0:
        raise ValueError("Quantidade deve ser > 0")
    # ... resto da validação
```

---

## 🧪 Testes

### Executar testes
```bash
python3 -m pytest tests/ -v
```

### Escrever teste
```python
def test_create_product():
    client = TestClient(app)
    response = client.post("/api/products", json={
        "name": "Test Product",
        "price": 99.99
    })
    assert response.status_code == 200
    assert response.json()["name"] == "Test Product"
```

---

## 📚 Estrutura de Projeto Recomendada

Ao adicionar novos recursos, mantenha:

```
NOVO_RECURSO/
├── models/
│   └── novo_recurso.py      # Definição do modelo
├── schemas/
│   └── novo_recurso.py      # Validação entrada/saída
├── routes/
│   └── novo_recurso.py      # Endpoints
├── services/
│   └── novo_recurso_service.py  # Lógica de negócio
└── tests/
    └── test_novo_recurso.py # Testes
```

---

## 🔄 Workflow de Desenvolvimento

### 1. Criar branch
```bash
git checkout -b feature/novo-recurso
```

### 2. Desenvolver
```bash
# Editar código
# Testar constantemente
# Commit frequente
```

### 3. Testar
```bash
python3 -m pytest
python3 -m pylint app/
```

### 4. Fazer Pull Request
```bash
git push origin feature/novo-recurso
```

---

## 📊 Variáveis de Ambiente

Criar `.env`:
```
DATABASE_URL=sqlite:///./ecommerce.db
DEBUG=True
API_KEY=sua-chave-aqui
```

Usar em código:
```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    debug: bool = False
    
settings = Settings()
```

---

## 🔌 Integração com Ferramentas

### VSCode Extensions
- Python
- Pylance
- Thunder Client (testar API)

### PyCharm
- Debugger integrado
- Inspeção de código
- Refactoring

### Postman
- Importar endpoints
- Testar manualmente
- Gerar documentação

---

## 🚀 Performance

### Otimizações
- Use índices no banco
- Eager loading para relacionamentos
- Cache de resultados frequentes

```python
# ❌ Ruim - N+1 queries
orders = db.query(Order).all()
for order in orders:
    print(order.items)  # Query para cada pedido

# ✅ Bom - Eager loading
orders = db.query(Order).options(
    joinedload(Order.items)
).all()
```

---

## 📝 Documentação

Sempre documente:
- ✅ Funções com docstrings
- ✅ Parâmetros com types
- ✅ Retornos esperados
- ✅ Exceções possíveis

```python
def validate_order(order: Order) -> bool:
    """Valida um pedido.
    
    Args:
        order: Pedido a validar
        
    Returns:
        bool: True se válido, False caso contrário
        
    Raises:
        ValueError: Se dados inválidos
    """
    if not order.items:
        raise ValueError("Pedido deve ter itens")
    return True
```

---

## 🎯 Checklist de Desenvolvimento

- [ ] Branch criado
- [ ] Código escrito
- [ ] Type hints adicionados
- [ ] Docstrings criadas
- [ ] Testes escritos
- [ ] Testes passando
- [ ] Lint passando
- [ ] Documentação atualizada
- [ ] Commit feito
- [ ] Pull request criado

---

Próximo: [09-PROJECT_STRUCTURE.md](09-PROJECT_STRUCTURE.md)
