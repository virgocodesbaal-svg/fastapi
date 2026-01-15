# 📡 API Overview - Visão Geral

## O que é esta API?

Uma **API REST** completa para gerenciar um e-commerce com catálogo de produtos e pedidos, com integração para compartilhar pedidos via WhatsApp.

---

## 🎯 Propósito

Fornecer um backend robusto para:
- 🛍️ Gerenciar catálogo de produtos
- 📦 Gerenciar pedidos de clientes
- 💬 Integração com WhatsApp
- 📊 Rastreamento de estoque
- 📈 Estatísticas de vendas

---

## 🏗️ Arquitetura

```
┌─────────────────┐
│  Cliente HTTP   │
└────────┬────────┘
         │
    ┌────▼────────────────┐
    │   FastAPI Server    │
    │  (main.py)          │
    └────┬──────────────┬──┘
         │              │
    ┌────▼───────┐  ┌───▼──────────┐
    │   Routes   │  │   Services   │
    │ (products) │  │ (business)   │
    │ (orders)   │  │ (logic)      │
    └────┬───────┘  └───┬──────────┘
         │              │
         └────┬─────────┘
              │
         ┌────▼──────────┐
         │  SQLAlchemy   │
         │     (ORM)     │
         └────┬──────────┘
              │
         ┌────▼──────────┐
         │ SQLite BD     │
         │ (ecommerce)   │
         └───────────────┘
```

---

## 🔄 Fluxo de Requisição

```
1. Cliente faz requisição HTTP
   ↓
2. FastAPI recebe em uma rota
   ↓
3. Valida dados com Pydantic (schema)
   ↓
4. Chama método em Service
   ↓
5. Service interage com banco via SQLAlchemy
   ↓
6. Retorna resposta ao cliente
```

---

## 📊 Componentes Principais

### 1. **Models** (Banco de Dados)
```python
Product, Order, OrderItem
```

### 2. **Schemas** (Validação)
```python
ProductCreate, OrderCreate, ProductResponse, etc
```

### 3. **Routes** (Endpoints)
```
GET/POST /api/products
GET/POST /api/orders
GET /api/orders/{id}/whatsapp
```

### 4. **Services** (Lógica)
```python
ProductService, OrderService
```

### 5. **Utils** (Utilitários)
```python
WhatsAppService
```

---

## 🌐 Tipos de Requisição

| Tipo | Uso |
|------|-----|
| **GET** | Obter dados |
| **POST** | Criar dados |
| **PUT** | Atualizar dados |
| **DELETE** | Deletar dados |

---

## 📨 Exemplo de Fluxo Completo

### 1️⃣ Criar Produto
```
POST /api/products
{
  "name": "iPhone 15",
  "price": 5999.99,
  "stock": 10
}
```

### 2️⃣ Criar Pedido
```
POST /api/orders
{
  "customer_name": "João",
  "customer_phone": "11987654321",
  "items": [
    {"product_id": 1, "quantity": 2}
  ]
}
```

### 3️⃣ Gerar Link WhatsApp
```
GET /api/orders/1/whatsapp
```

### 4️⃣ Cliente recebe link
```
https://wa.me/5511987654321?text=🛒%20*RESUMO%20DO%20PEDIDO*...
```

---

## 📈 Recursos Disponíveis

| Recurso | Métodos | Descrição |
|---------|---------|-----------|
| **/products** | GET, POST | CRUD de produtos |
| **/orders** | GET, POST | CRUD de pedidos |
| **/orders/{id}/whatsapp** | GET | Gerar link WhatsApp |

---

## 🔐 Segurança (Implementado)

✅ Validação de entrada (Pydantic)  
✅ CORS habilitado  
✅ Tratamento de erros  
✅ Validação de estoque  

---

## 📊 Banco de Dados

### Tabelas

**products**
- id, name, price, stock, category, etc

**orders**
- id, customer_name, customer_phone, status, etc

**order_items**
- id, order_id, product_id, quantity, subtotal, etc

---

## 🚀 Próximos Passos

- Explore [05-ENDPOINTS.md](05-ENDPOINTS.md)
- Veja exemplos em [10-CODE_EXAMPLES.md](10-CODE_EXAMPLES.md)
- Entenda a arquitetura em [07-ARCHITECTURE.md](07-ARCHITECTURE.md)

---

Próximo: [05-ENDPOINTS.md](05-ENDPOINTS.md)
