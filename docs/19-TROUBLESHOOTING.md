# 🔧 Troubleshooting - Solução de Problemas

## Problemas Comuns

### "ModuleNotFoundError: No module named 'fastapi'"
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### "Address already in use"
```bash
# Mude a porta
python3 -m uvicorn main:app --port 8001
```

### "no such table: products"
```bash
python3 seed.py
```

### "sqlite3.OperationalError"
```bash
# Recrie o banco
rm ecommerce.db
python3 seed.py
```

### Servidor lento
- Adicione índices
- Use eager loading
- Implemente paginação
- Adicione cache

### Erro 404 em `/api/products`
- Verifique se rota está registrada em `main.py`
- Teste com `/docs`

### Erro de CORS
```python
# Ajuste em main.py
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Seu frontend
)
```

---

## Debug

### Modo verbose
```bash
python3 -m uvicorn main:app --log-level debug
```

### Print debugging
```python
print(f"Debug: {product}")
```

### Logs
```python
import logging
logger = logging.getLogger(__name__)
logger.info(f"Criando pedido: {order}")
```

---

Próximo: [20-FAQ.md](20-FAQ.md)
