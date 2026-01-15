# 🛒 Backend E-commerce com WhatsApp

Backend completo para um e-commerce com catálogo de produtos e fechamento de pedidos via WhatsApp.

## 🚀 Características

- ✅ **API REST completa** com FastAPI
- ✅ **Catálogo de Produtos** - CRUD completo
- ✅ **Sistema de Pedidos** - Criar, atualizar, listar
- ✅ **Integração WhatsApp** - Enviar resumo de pedidos via link
- ✅ **Banco de Dados SQLite** - Leve e fácil de usar
- ✅ **Validação de Estoque** - Controle de disponibilidade
- ✅ **Filtros e Buscas** - Produtos por categoria
- ✅ **Rastreamento de Pedidos** - Status de progresso

## 📋 Pré-requisitos

- Python 3.9+
- pip (gerenciador de pacotes Python)
- SQLite (incluído no Python)

## 🔧 Instalação

### 1. Clone ou prepare o projeto

```bash
cd /home/baal/Documents/projetos/fastapi
```

### 2. Crie um ambiente virtual

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

## 📦 Estrutura do Projeto

```
fastapi/
├── app/
│   ├── models/           # Modelos de banco de dados
│   │   ├── product.py    # Modelo de Produto
│   │   └── order.py      # Modelos de Pedido
│   ├── schemas/          # Schemas de validação (Pydantic)
│   │   ├── product.py
│   │   └── order.py
│   ├── routes/           # Endpoints da API
│   │   ├── products.py   # Rotas de produtos
│   │   └── orders.py     # Rotas de pedidos
│   ├── services/         # Lógica de negócio
│   │   ├── product_service.py
│   │   └── order_service.py
│   ├── utils/            # Utilitários
│   │   └── whatsapp.py   # Integração WhatsApp
│   └── database.py       # Configuração do banco
├── main.py               # Aplicação principal
├── seed.py               # Script para popular BD
├── requirements.txt      # Dependências
└── ecommerce.db          # Banco de dados SQLite
```

## 🚀 Como Executar

### 1. Crie as tabelas e popule com dados de teste

```bash
python seed.py
```

### 2. Inicie o servidor

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

O servidor estará disponível em `http://localhost:8000`

### 3. Acesse a documentação interativa

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📚 Endpoints da API

### Produtos

#### Criar Produto
```bash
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

#### Listar Produtos
```bash
GET /api/products
GET /api/products?skip=0&limit=10
GET /api/products?category=Eletrônicos
GET /api/products?search=iPhone
GET /api/products?only_active=true
```

#### Buscar Produto
```bash
GET /api/products/{id}
```

#### Atualizar Produto
```bash
PUT /api/products/{id}
Content-Type: application/json

{
  "price": 4999.99,
  "stock": 15
}
```

#### Deletar Produto
```bash
DELETE /api/products/{id}
```

#### Listar Categorias
```bash
GET /api/products/categories/list
```

### Pedidos

#### Criar Pedido
```bash
POST /api/orders
Content-Type: application/json

{
  "customer_name": "João Silva",
  "customer_phone": "11987654321",
  "customer_email": "joao@example.com",
  "payment_method": "credit_card",
  "delivery_address": "Rua das Flores, 123",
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

#### Listar Pedidos
```bash
GET /api/orders
GET /api/orders?skip=0&limit=10
GET /api/orders?status=pending
GET /api/orders?customer_phone=11987654321
```

#### Buscar Pedido
```bash
GET /api/orders/{id}
```

#### Atualizar Pedido
```bash
PUT /api/orders/{id}
Content-Type: application/json

{
  "status": "confirmed",
  "delivery_address": "Novo endereço"
}
```

#### Cancelar Pedido
```bash
POST /api/orders/{id}/cancel
```

#### Gerar Link WhatsApp
```bash
GET /api/orders/{id}/whatsapp
```

**Resposta:**
```json
{
  "order_id": 1,
  "customer_phone": "11987654321",
  "whatsapp_link": "https://wa.me/5511987654321?text=...",
  "message": "🛒 *RESUMO DO PEDIDO #1*\n..."
}
```

#### Enviar via WhatsApp (simula envio)
```bash
POST /api/orders/{id}/send-whatsapp
```

#### Estatísticas de Pedidos
```bash
GET /api/orders/stats/summary
```

## 🧪 Testando com cURL

### Criar um produto
```bash
curl -X POST http://localhost:8000/api/products \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Novo Produto",
    "description": "Descrição",
    "price": 99.99,
    "category": "Eletrônicos",
    "stock": 5
  }'
```

### Listar produtos
```bash
curl http://localhost:8000/api/products
```

### Criar um pedido
```bash
curl -X POST http://localhost:8000/api/orders \
  -H "Content-Type: application/json" \
  -d '{
    "customer_name": "Maria Silva",
    "customer_phone": "11999999999",
    "customer_email": "maria@example.com",
    "delivery_address": "Rua ABC, 456",
    "items": [
      {
        "product_id": 1,
        "quantity": 2
      }
    ]
  }'
```

### Gerar link WhatsApp
```bash
curl http://localhost:8000/api/orders/1/whatsapp
```

## 🔗 Integração WhatsApp

O backend gera links de WhatsApp para:

1. **Enviar resumo do pedido** ao cliente
2. **Confirmar o pedido** via WhatsApp
3. **Atualizar status** da entrega

### Exemplo de uso:

```python
from app.utils.whatsapp import WhatsAppService

# Gerar link para enviar mensagem
link = WhatsAppService.generate_whatsapp_link(
    phone_number="11987654321",
    message="Olá! Seu pedido foi confirmado."
)

# Enviar notificação (simula envio)
notification = WhatsAppService.send_whatsapp_notification(
    phone_number="11987654321",
    message="Seu pedido está sendo preparado!"
)
```

### Formato do Link

- **Desktop**: `https://wa.me/{phone}?text={message}`
- **Mobile**: Mesmo formato, abre automaticamente o WhatsApp

### Telefone com Código do País

Para Brasil: `5511987654321` (55 = código, 11 = DDD, 987654321 = número)

## 📊 Modelos de Dados

### Produto
```
- id: Integer (Primary Key)
- name: String (Único)
- description: String
- price: Float
- category: String
- stock: Integer
- image_url: String
- is_active: Boolean
- created_at: DateTime
- updated_at: DateTime
```

### Pedido
```
- id: Integer (Primary Key)
- customer_name: String
- customer_phone: String
- customer_email: String
- status: String (pending, confirmed, shipped, delivered, cancelled)
- total_amount: Float
- payment_method: String
- delivery_address: String
- notes: String
- created_at: DateTime
- updated_at: DateTime
- items: List[OrderItem]
```

### Item do Pedido
```
- id: Integer (Primary Key)
- order_id: Integer (Foreign Key)
- product_id: Integer (Foreign Key)
- quantity: Integer
- unit_price: Float
- subtotal: Float
```

## 🔐 Boas Práticas

1. **Validação de Estoque**: Antes de criar um pedido, verifica disponibilidade
2. **Soft Delete**: Pode desativar produtos com `is_active = false`
3. **Histórico**: Mantém `created_at` e `updated_at` para auditoria
4. **Relacionamentos**: Usa Foreign Keys para integridade referencial
5. **Tratamento de Erros**: Retorna mensagens claras de erro

## 🚀 Melhorias Futuras

- [ ] Autenticação e autorização (JWT)
- [ ] Integração com gateway de pagamento (Stripe, PayPal)
- [ ] Sistema de cupons e descontos
- [ ] Integração com API oficial do WhatsApp
- [ ] Notificações por email
- [ ] Dashboard administrativo
- [ ] Sistema de avaliações e comentários
- [ ] Carrinho de compras persistente
- [ ] Relatórios e analytics
- [ ] Cache com Redis

## 📞 Suporte

Para dúvidas ou sugestões, entre em contato!

## 📄 Licença

MIT License - Sinta-se livre para usar este projeto!

---

**Desenvolvido com ❤️ usando FastAPI**
