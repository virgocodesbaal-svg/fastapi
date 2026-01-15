# 🚀 Guia Rápido de Inicialização

## ⚡ Iniciar o Servidor (forma rápida)

### Opção 1: Usando script bash
```bash
cd /home/baal/Documents/projetos/fastapi
chmod +x start.sh
./start.sh
```

### Opção 2: Manualmente (com venv ativado)
```bash
cd /home/baal/Documents/projetos/fastapi
source venv/bin/activate
python3 -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Opção 3: Com porta customizada
```bash
cd /home/baal/Documents/projetos/fastapi
source venv/bin/activate
python3 -m uvicorn main:app --reload --host 0.0.0.0 --port 8001
```

## 📚 Acessar a Documentação

Após iniciar o servidor, abra no navegador:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

## 🧪 Testar Endpoints

### Listar Produtos
```bash
curl http://localhost:8000/api/products
```

### Criar Produto
```bash
curl -X POST http://localhost:8000/api/products \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Novo Produto",
    "description": "Descrição",
    "price": 99.99,
    "category": "Eletrônicos",
    "stock": 10
  }'
```

### Listar Pedidos
```bash
curl http://localhost:8000/api/orders
```

### Criar Pedido
```bash
curl -X POST http://localhost:8000/api/orders \
  -H "Content-Type: application/json" \
  -d '{
    "customer_name": "João Silva",
    "customer_phone": "11987654321",
    "customer_email": "joao@example.com",
    "delivery_address": "Rua das Flores, 123",
    "items": [
      {
        "product_id": 1,
        "quantity": 2
      }
    ]
  }'
```

### Gerar Link WhatsApp
```bash
curl http://localhost:8000/api/orders/1/whatsapp
```

## 📁 Estrutura do Projeto

```
fastapi/
├── app/
│   ├── models/           # Modelos de BD (Product, Order, OrderItem)
│   ├── schemas/          # Validação de dados (Pydantic)
│   ├── routes/           # Endpoints da API
│   ├── services/         # Lógica de negócio
│   ├── utils/            # Utilitários (WhatsApp)
│   └── database.py       # Configuração do BD
├── main.py               # Aplicação principal
├── seed.py               # Script para popular BD
├── requirements.txt      # Dependências
├── start.sh              # Script para iniciar
└── README.md             # Documentação completa
```

## 🔧 Comandos Úteis

### Resetar banco de dados
```bash
cd /home/baal/Documents/projetos/fastapi
source venv/bin/activate
rm -f ecommerce.db
python3 seed.py
```

### Executar testes
```bash
cd /home/baal/Documents/projetos/fastapi
source venv/bin/activate
python3 -m pytest tests/ -v
```

### Verificar saúde da API
```bash
curl http://localhost:8000/health
```

## ✨ Funcionalidades Implementadas

✅ CRUD de Produtos
✅ CRUD de Pedidos
✅ Validação de Estoque
✅ Integração WhatsApp
✅ Filtros e Buscas
✅ Rastreamento de Pedidos
✅ Documentação Interativa
✅ Banco de Dados SQLite

---

**Desenvolvido com FastAPI + SQLAlchemy + SQLite**
