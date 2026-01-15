# 🎯 Primeira Execução

## Seu Primeiro Pedido (5 minutos)

Neste guia, você vai:
1. Criar um produto
2. Criar um pedido
3. Gerar um link WhatsApp

---

## 📚 Pré-requisito

Servidor rodando em http://localhost:8000

Se não estiver:
```bash
source venv/bin/activate
python3 -m uvicorn main:app --reload --port 8000
```

---

## ✨ Passo 1: Acessar a Documentação

Abra no navegador:
```
http://localhost:8000/docs
```

Você verá a documentação interativa do Swagger UI!

---

## 📝 Passo 2: Criar um Produto

### Método 1: Via Swagger UI (Recomendado)
1. Clique em **POST /api/products**
2. Clique em "Try it out"
3. Coloque no JSON:
```json
{
  "name": "Meu Primeiro Produto",
  "description": "Um produto incrível",
  "price": 99.99,
  "category": "Eletrônicos",
  "stock": 20
}
```
4. Clique em "Execute"
5. ✅ Você verá o produto criado com ID

### Método 2: Via cURL
```bash
curl -X POST http://localhost:8000/api/products \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Meu Primeiro Produto",
    "description": "Um produto incrível",
    "price": 99.99,
    "category": "Eletrônicos",
    "stock": 20
  }'
```

**Anote o ID do produto criado!** (ex: 9)

---

## 🛒 Passo 3: Criar um Pedido

### Via Swagger UI
1. Clique em **POST /api/orders**
2. Clique em "Try it out"
3. Coloque no JSON (substitua `product_id` pelo ID do seu produto):
```json
{
  "customer_name": "João Silva",
  "customer_phone": "11987654321",
  "customer_email": "joao@example.com",
  "delivery_address": "Rua das Flores, 123, São Paulo",
  "items": [
    {
      "product_id": 9,
      "quantity": 2
    }
  ]
}
```
4. Clique em "Execute"
5. ✅ Você verá o pedido criado com ID

**Anote o ID do pedido!** (ex: 2)

---

## 💬 Passo 4: Gerar Link WhatsApp

### Via Swagger UI
1. Clique em **GET /api/orders/{order_id}/whatsapp**
2. Clique em "Try it out"
3. Substitua `order_id` pelo ID do seu pedido (ex: 2)
4. Clique em "Execute"
5. ✅ Você verá um link para WhatsApp!

### Via cURL
```bash
curl http://localhost:8000/api/orders/2/whatsapp
```

---

## 🎉 Resultado Final

Você deve ver uma resposta como:
```json
{
  "order_id": 2,
  "customer_phone": "11987654321",
  "whatsapp_link": "https://wa.me/5511987654321?text=...",
  "message": "🛒 *RESUMO DO PEDIDO #2*\n..."
}
```

---

## 🧪 Testar Mais Endpoints

Agora tente:
- **GET /api/products** - Listar todos os produtos
- **GET /api/orders** - Listar todos os pedidos
- **GET /api/orders/2** - Buscar pedido específico
- **GET /api/health** - Verificar saúde da API

---

## 🚀 Próximos Passos

Depois de testar, explore:
- [05-ENDPOINTS.md](05-ENDPOINTS.md) - Todos os endpoints
- [10-CODE_EXAMPLES.md](10-CODE_EXAMPLES.md) - Exemplos de código
- [08-DEVELOPMENT.md](08-DEVELOPMENT.md) - Desenvolvimento

---

**Parabéns! 🎊 Você já sabe usar a API!**

Próximo: [04-API_OVERVIEW.md](04-API_OVERVIEW.md)
