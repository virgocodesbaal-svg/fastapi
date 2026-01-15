# ⚠️ Error Handling - Tratamento de Erros

## Hierarquia de Erros

```
Erro (HTTP)
├── 400 Bad Request - Dados inválidos
├── 404 Not Found - Recurso não encontrado
├── 409 Conflict - Conflito (ex: produto duplicado)
├── 422 Unprocessable Entity - Validação falhou
└── 500 Server Error - Erro interno
```

---

## Tratamento por Camada

### Schema (422 Unprocessable)
```python
# Pydantic valida automaticamente
class ProductCreate(BaseModel):
    price: float = Field(..., gt=0)

# Se price <= 0:
# {"detail": "ensure this value is greater than 0"}
```

### Service (400 Bad Request)
```python
@staticmethod
def create_order(db: Session, order: OrderCreate):
    if not ProductService.check_stock(db, product_id, qty):
        raise HTTPException(
            status_code=400,
            detail="Estoque insuficiente"
        )
```

### Database (500 Server Error)
```python
# Erro de constraint
try:
    db.commit()
except IntegrityError:
    db.rollback()
    raise HTTPException(
        status_code=500,
        detail="Erro ao salvar dados"
    )
```

---

## Exemplos Comuns

### 1. Produto não encontrado
```python
@router.get("/api/products/{id}")
def get_product(id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == id).first()
    
    if not product:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    
    return product
```

### 2. Estoque insuficiente
```python
if product.stock < quantity:
    raise HTTPException(
        status_code=400,
        detail=f"Estoque insuficiente. Disponível: {product.stock}"
    )
```

### 3. Validação personalizada
```python
if not re.match(r'^\d{10,20}$', customer_phone):
    raise HTTPException(
        status_code=422,
        detail="Número de telefone inválido"
    )
```

---

## Estrutura de Resposta de Erro

```json
{
  "detail": "Mensagem de erro clara"
}
```

ou

```json
{
  "detail": [
    {
      "loc": ["body", "price"],
      "msg": "ensure this value is greater than 0",
      "type": "value_error.number.not_gt"
    }
  ]
}
```

---

## Best Practices

✅ Mensagens claras  
✅ Status code apropriado  
✅ Tratamento de exceções  
✅ Logging de erros  

---

Próximo: [14-TESTING.md](14-TESTING.md)
