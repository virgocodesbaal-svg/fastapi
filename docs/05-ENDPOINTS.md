# 🌐 Endpoints - Documentação Completa

## Prefixo Base

Todos os endpoints começam com:
```
http://localhost:8000
```

---

## 🛍️ PRODUTOS

### ✨ Criar Produto
```http
POST /api/products
Content-Type: application/json

{
  "name": "iPhone 15",
  "description": "Smartphone Apple",
  "price": 5999.99,
  "category": "Eletrônicos",
  "stock": 10,
  "image_url": "https://...",
  "is_active": true
}
```

**Resposta (201)**
```json
{
  "id": 1,
  "name": "iPhone 15",
  "price": 5999.99,
  "stock": 10,
  "created_at": "2026-01-14T..."
}
```

---

### 📋 Listar Produtos
```http
GET /api/products
GET /api/products?skip=0&limit=10
GET /api/products?category=Eletrônicos
GET /api/products?search=iPhone
GET /api/products?only_active=true
```

**Resposta (200)**
```json
[
  {
    "id": 1,
    "name": "iPhone 15",
    "price": 5999.99,
    "stock": 10,
    "category": "Eletrônicos"
  }
]
```

---

### 🔍 Buscar Produto
```http
GET /api/products/{id}
```

**Exemplo**
```http
GET /api/products/1
```

**Resposta (200)**
```json
{
  "id": 1,
  "name": "iPhone 15",
  "description": "Smartphone Apple",
  "price": 5999.99,
  "stock": 10,
  "category": "Eletrônicos"
}
```

---

### ✏️ Atualizar Produto
```http
PUT /api/products/{id}
Content-Type: application/json

{
  "price": 4999.99,
  "stock": 20
}
```

**Resposta (200)**
```json
{
  "id": 1,
  "name": "iPhone 15",
  "price": 4999.99,
  "stock": 20
}
```

---

### 🗑️ Deletar Produto
```http
DELETE /api/products/{id}
```

**Resposta (200)**
```json
{
  "message": "Produto deletado com sucesso"
}
```

---

### 📂 Listar Categorias
```http
GET /api/products/categories/list
```

**Resposta (200)**
```json
{
  "categories": ["Eletrônicos", "Acessórios", "Computadores"]
}
```

---

## 📦 PEDIDOS

### ➕ Criar Pedido
```http
POST /api/orders
Content-Type: application/json

{
  "customer_name": "João Silva",
  "customer_phone": "11987654321",
  "customer_email": "joao@example.com",
  "payment_method": "credit_card",
  "delivery_address": "Rua ABC, 123",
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
}
```

**Resposta (200)**
```json
{
  "id": 1,
  "customer_name": "João Silva",
  "customer_phone": "11987654321",
  "status": "pending",
  "total_amount": 12999.97,
  "items": [
    {
      "id": 1,
      "product_id": 1,
      "quantity": 2,
      "unit_price": 5999.99,
      "subtotal": 11999.98
    }
  ]
}
```

---

### 📋 Listar Pedidos
```http
GET /api/orders
GET /api/orders?skip=0&limit=10
GET /api/orders?status=pending
GET /api/orders?customer_phone=11987654321
```

**Resposta (200)**
```json
[
  {
    "id": 1,
    "customer_name": "João Silva",
    "status": "pending",
    "total_amount": 12999.97
  }
]
```

---

### 🔍 Buscar Pedido
```http
GET /api/orders/{id}
```

**Resposta (200)**
```json
{
  "id": 1,
  "customer_name": "João Silva",
  "customer_phone": "11987654321",
  "status": "pending",
  "total_amount": 12999.97,
  "items": [...]
}
```

---

### ✏️ Atualizar Pedido
```http
PUT /api/orders/{id}
Content-Type: application/json

{
  "status": "confirmed",
  "delivery_address": "Novo endereço"
}
```

---

### ❌ Cancelar Pedido
```http
POST /api/orders/{id}/cancel
```

**Resposta (200)**
```json
{
  "message": "Pedido cancelado com sucesso"
}
```

---

## 💬 WHATSAPP

### 📱 Gerar Link WhatsApp
```http
GET /api/orders/{id}/whatsapp
```

**Resposta (200)**
```json
{
  "order_id": 1,
  "customer_phone": "11987654321",
  "whatsapp_link": "https://wa.me/5511987654321?text=🛒...",
  "message": "🛒 *RESUMO DO PEDIDO #1*\n..."
}
```

---

### 📤 Enviar via WhatsApp
```http
POST /api/orders/{id}/send-whatsapp
```

**Resposta (200)**
```json
{
  "order_id": 1,
  "status": "success",
  "message": "Mensagem agendada para envio via WhatsApp",
  "whatsapp_link": "https://wa.me/..."
}
```

---

## 📊 ESTATÍSTICAS

### 📈 Estatísticas de Pedidos
```http
GET /api/orders/stats/summary
```

**Resposta (200)**
```json
{
  "total_orders": 15,
  "total_revenue": 45999.99,
  "pending_orders": 3
}
```

---

## 🏥 HEALTH

### ✅ Health Check
```http
GET /health
```

**Resposta (200)**
```json
{
  "status": "healthy",
  "service": "e-commerce-api"
}
```

---

## 🔑 Status Codes

| Código | Significado |
|--------|-------------|
| **200** | OK - Sucesso |
| **201** | Created - Recurso criado |
| **400** | Bad Request - Erro na requisição |
| **404** | Not Found - Recurso não encontrado |
| **500** | Server Error - Erro interno |

---

## 📝 Validações

### Campos Obrigatórios

**Produto:**
- name (string, 1-255 caracteres)
- price (float, > 0)

**Pedido:**
- customer_name (string, 1-255 caracteres)
- customer_phone (string, 10-20 caracteres)
- items (lista, mínimo 1 item)

**Item do Pedido:**
- product_id (integer)
- quantity (integer, > 0)

---

## 🧪 Testar Endpoints

### Com cURL
```bash
# Listar produtos
curl http://localhost:8000/api/products

# Criar pedido
curl -X POST http://localhost:8000/api/orders \
  -H "Content-Type: application/json" \
  -d '{...}'
```

### Com Postman
1. Importe a coleção
2. Configure ambiente
3. Teste endpoints

### Com Swagger UI
1. Acesse http://localhost:8000/docs
2. Clique em cada endpoint
3. Clique em "Try it out"
4. Execute

---

Próximo: [06-DATABASE.md](06-DATABASE.md)
