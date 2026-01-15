# 🔒 Security - Segurança

## CORS

```python
# app/main.py
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Customize em produção
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

## HTTPS

Em produção, sempre use HTTPS:

```bash
# Com Let's Encrypt (Gratuito)
certbot certonly --standalone -d seu-dominio.com
```

---

## Validação de Entrada

Sempre validar inputs com Pydantic:

```python
class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    price: float = Field(..., gt=0)
```

---

## Rate Limiting

```python
from slowapi import Limiter

limiter = Limiter(key_func=get_remote_address)

@router.get("/api/products")
@limiter.limit("100/minute")
def list_products(db: Session):
    return db.query(Product).all()
```

---

## Autenticação (Futuro)

```python
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer

security = HTTPBearer()

@router.post("/api/products")
async def create_product(
    product: ProductCreate,
    credentials = Depends(security)
):
    # Verificar token
    token = credentials.credentials
    # ...
```

---

## Secrets

Nunca commitar secrets:

```bash
# .env
API_KEY=sua-chave-secreta
DATABASE_PASSWORD=senha
```

```bash
# .gitignore
.env
.env.local
secrets.json
```

---

## SQL Injection Prevention

SQLAlchemy ORM protege contra SQL injection:

```python
# ✅ Seguro - ORM
user = db.query(User).filter(User.email == email).first()

# ❌ Inseguro - SQL bruto
db.execute(f"SELECT * FROM users WHERE email = '{email}'")
```

---

Próximo: [19-TROUBLESHOOTING.md](19-TROUBLESHOOTING.md)
