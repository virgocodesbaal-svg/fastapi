# 🗄️ Database - Estrutura do Banco

## Visão Geral

Banco de dados **SQLite** com 3 tabelas relacionadas:
- **products** - Catálogo de produtos
- **orders** - Pedidos dos clientes
- **order_items** - Itens de cada pedido

---

## 📊 Diagrama ER

```
┌─────────────┐
│  PRODUCTS   │
├─────────────┤
│ id (PK)     │◄────┐
│ name        │     │
│ price       │     │
│ stock       │     │
│ category    │     │
│ created_at  │     │
└─────────────┘     │
                    │
                ┌───────────────┐
                │ ORDER_ITEMS   │
                ├───────────────┤
                │ id (PK)       │
                │ order_id (FK) │──────┐
                │ product_id(FK)│──────┤
                │ quantity      │      │
                │ unit_price    │      │
                │ subtotal      │      │
                └───────────────┘      │
                                       │
                        ┌──────────────┐
                        │ ORDERS       │
                        ├──────────────┤
                        │ id (PK)      │
                        │ customer_name│
                        │ status       │
                        │ total_amount │
                        │ created_at   │
                        └──────────────┘
```

---

## 📋 Tabela: PRODUCTS

### Estrutura

| Coluna | Tipo | Constraints | Descrição |
|--------|------|-------------|-----------|
| **id** | INTEGER | PRIMARY KEY | ID único |
| **name** | VARCHAR(255) | NOT NULL, UNIQUE | Nome do produto |
| **description** | VARCHAR(1000) | | Descrição longa |
| **price** | FLOAT | NOT NULL | Preço em R$ |
| **category** | VARCHAR(100) | INDEX | Categoria |
| **stock** | INTEGER | DEFAULT 0 | Quantidade em estoque |
| **image_url** | VARCHAR(500) | | URL da imagem |
| **is_active** | BOOLEAN | DEFAULT TRUE | Produto ativo? |
| **created_at** | DATETIME | DEFAULT NOW | Data criação |
| **updated_at** | DATETIME | DEFAULT NOW | Data atualização |

### Exemplos de Dados

```json
{
  "id": 1,
  "name": "iPhone 14 Pro",
  "description": "Smartphone Apple com câmera avançada",
  "price": 5999.99,
  "category": "Eletrônicos",
  "stock": 10,
  "image_url": "https://...",
  "is_active": true,
  "created_at": "2026-01-14T10:30:00"
}
```

---

## 📦 Tabela: ORDERS

### Estrutura

| Coluna | Tipo | Constraints | Descrição |
|--------|------|-------------|-----------|
| **id** | INTEGER | PRIMARY KEY | ID único |
| **customer_name** | VARCHAR(255) | NOT NULL | Nome do cliente |
| **customer_phone** | VARCHAR(20) | NOT NULL | Telefone (WhatsApp) |
| **customer_email** | VARCHAR(255) | | Email do cliente |
| **status** | VARCHAR(50) | DEFAULT 'pending' | Status do pedido |
| **total_amount** | FLOAT | DEFAULT 0 | Valor total |
| **payment_method** | VARCHAR(100) | | Forma de pagamento |
| **delivery_address** | VARCHAR(500) | | Endereço de entrega |
| **notes** | VARCHAR(1000) | | Observações |
| **created_at** | DATETIME | DEFAULT NOW | Data criação |
| **updated_at** | DATETIME | DEFAULT NOW | Data atualização |

### Status Possíveis

- `pending` - Aguardando confirmação
- `confirmed` - Confirmado
- `shipped` - Enviado
- `delivered` - Entregue
- `cancelled` - Cancelado

### Exemplos de Dados

```json
{
  "id": 1,
  "customer_name": "João Silva",
  "customer_phone": "11987654321",
  "customer_email": "joao@example.com",
  "status": "pending",
  "total_amount": 5999.99,
  "payment_method": "credit_card",
  "delivery_address": "Rua das Flores, 123",
  "created_at": "2026-01-14T11:00:00"
}
```

---

## 🛒 Tabela: ORDER_ITEMS

### Estrutura

| Coluna | Tipo | Constraints | Descrição |
|--------|------|-------------|-----------|
| **id** | INTEGER | PRIMARY KEY | ID único |
| **order_id** | INTEGER | NOT NULL, FK | Referência Order |
| **product_id** | INTEGER | NOT NULL, FK | Referência Product |
| **quantity** | INTEGER | NOT NULL | Quantidade |
| **unit_price** | FLOAT | NOT NULL | Preço unitário |
| **subtotal** | FLOAT | NOT NULL | Total (qty × price) |

### Exemplos de Dados

```json
{
  "id": 1,
  "order_id": 1,
  "product_id": 1,
  "quantity": 2,
  "unit_price": 5999.99,
  "subtotal": 11999.98
}
```

---

## 🔑 Relacionamentos

### Product → OrderItem (1:N)
Um produto pode estar em vários pedidos (muitos order_items).

```sql
SELECT * FROM order_items WHERE product_id = 1;
```

### Order → OrderItem (1:N)
Um pedido pode ter vários itens.

```sql
SELECT * FROM order_items WHERE order_id = 1;
```

---

## 📝 Queries Úteis

### Listar Produtos por Categoria
```sql
SELECT * FROM products WHERE category = 'Eletrônicos';
```

### Listar Pedidos Pendentes
```sql
SELECT * FROM orders WHERE status = 'pending';
```

### Total de Vendas
```sql
SELECT SUM(total_amount) FROM orders WHERE status = 'delivered';
```

### Itens de um Pedido
```sql
SELECT oi.*, p.name 
FROM order_items oi
JOIN products p ON oi.product_id = p.id
WHERE oi.order_id = 1;
```

### Produtos com Baixo Estoque
```sql
SELECT * FROM products WHERE stock < 5;
```

---

## 🔒 Integridade Referencial

### Foreign Keys

- `order_items.order_id` → `orders.id`
- `order_items.product_id` → `products.id`

### Cascata Delete

Ao deletar um pedido:
- Todos os `order_items` relacionados são deletados automaticamente

---

## 📈 Índices

Para melhor performance:

```sql
-- Índices criados automaticamente
CREATE INDEX idx_products_category ON products(category);
CREATE INDEX idx_products_name ON products(name);
CREATE INDEX idx_orders_status ON orders(status);
CREATE INDEX idx_orders_phone ON orders(customer_phone);
```

---

## 💾 Arquivo do Banco

```
ecommerce.db
```

Localizado na raiz do projeto.

---

## 🔄 Transações

Todas as operações de criação/atualização usam transações:

```python
db.commit()  # Confirma mudanças
db.rollback()  # Desfaz mudanças
```

---

## 📊 Estadísticas do Banco

Após executar `seed.py`:

- **Tabelas**: 3
- **Produtos**: 8
- **Pedidos**: 1
- **Itens de Pedido**: 2
- **Tamanho**: ~36 KB

---

Próximo: [07-ARCHITECTURE.md](07-ARCHITECTURE.md)
