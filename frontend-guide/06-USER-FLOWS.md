# 🔄 Fluxos de Usuário

## 1. Fluxo de Compra Completo

```
Home
  ↓
Clica em "Ver Mais" ou vai para /produtos
  ↓
Produtos carregam via GET /api/products
  ↓
Filtra por categoria ou busca por nome
  ↓
Clica em um produto → /produtos/:id
  ↓
GET /api/products/:id → mostra detalhes
  ↓
Clica "Adicionar ao Carrinho"
  ↓
Salva no cart (localStorage) + Toast "Adicionado!"
  ↓
Clica ícone do carrinho → /carrinho
  ↓
Mostra itens com quantidades editáveis
  ↓
Clica "Finalizar Compra" → /checkout
  ↓
Preenche formulário (nome, telefone)
  ↓
Valida dados + verifica stock
  ↓
POST /api/orders
  ↓
Mostra /pedido/:id (confirmação)
  ↓
Clica botão WhatsApp
  ↓
Abre chat WhatsApp com link pré-preenchido
```

---

## 2. Fluxo de Filtros

```
Usuario em /produtos
  ↓
Seleciona categoria
  ↓
GET /api/products?category=Eletrônicos
  ↓
Lista atualiza
  ↓
Busca por nome
  ↓
GET /api/products (filtro no frontend ou backend)
  ↓
Lista atualiza
  ↓
Pagina resultados
  ↓
GET /api/products?skip=10&limit=10
```

---

## 3. Fluxo de Criação de Pedido

```
Usuario em /checkout
  ↓
Preenche:
  - Nome completo (obrigatório, min 3 chars)
  - Telefone (obrigatório, 10-20 dígitos)
  ↓
Frontend valida campos
  ↓
Clica "Criar Pedido"
  ↓
POST /api/orders {
    customer_name: "João Silva",
    customer_phone: "5599999999",
    items: [
      { product_id: 1, quantity: 2 },
      { product_id: 3, quantity: 1 }
    ]
  }
  ↓
Servidor valida stock + reduz quantidade
  ↓
Retorna 200 com order.id
  ↓
Redireciona para /pedido/{order.id}
  ↓
Mostra confirmação + botão WhatsApp
  ↓
Limpa carrinho (localStorage)
```

---

## 4. Fluxo WhatsApp

```
Usuario em /pedido/:id
  ↓
Clica "Enviar via WhatsApp"
  ↓
Gera mensagem:

"Olá! Gostaria de confirmar meu pedido:

Pedido #1
Cliente: João Silva

📦 Itens:
- Produto X (2x) = R$ 199,98
- Produto Y (1x) = R$ 99,99

💰 Total: R$ 299,97

Obrigado!"
  ↓
Abre link: whatsapp://send?phone=55999999999&text=...
```

---

## 5. Fluxo de Tratamento de Erro

```
Usuario tenta criar pedido
  ↓
Estoque insuficiente
  ↓
API retorna 400 "Estoque insuficiente"
  ↓
Frontend mostra Alert vermelha
  ↓
Usuario volta ao /carrinho
  ↓
Remove item com estoque baixo
  ↓
Tenta novamente
```

---

Próximo: [07-DESIGN-SYSTEM.md](07-DESIGN-SYSTEM.md)
