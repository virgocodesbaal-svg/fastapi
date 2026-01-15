# 📄 Páginas

## Rotas da Aplicação

```
/                    → Home (catálogo)
/produtos            → Lista de produtos (com filtros)
/produtos/:id        → Detalhe do produto
/carrinho            → Carrinho de compras
/checkout            → Criar pedido
/pedido/:id          → Confirmação do pedido
```

---

## Home (/)

**Componentes**:
- Header com logo + navegação
- Banner/hero
- Produtos em destaque
- Footer

**Dados**:
- GET `/health` - verificar conexão
- GET `/api/products?limit=6` - produtos em destaque

---

## Lista de Produtos (/produtos)

**Componentes**:
- Header
- Filtros (categoria, preço)
- Busca por nome
- Paginação
- Lista de produtos
- Footer

**Dados**:
- GET `/api/products` - listar todos
- GET `/api/products?category=X` - filtrar
- GET `/api/products?skip=10&limit=10` - paginar

---

## Detalhe do Produto (/produtos/:id)

**Componentes**:
- Header
- Imagem (placeholder)
- Nome, preço, descrição
- Stock disponível
- Botão "Adicionar ao Carrinho"
- Produtos relacionados
- Footer

**Dados**:
- GET `/api/products/{id}` - detalhe
- GET `/api/products?category=X` - relacionados

---

## Carrinho (/carrinho)

**Componentes**:
- Header
- Lista de itens
- Quantidades editáveis
- Subtotal/Total
- Botão "Finalizar Compra"
- Continuar Comprando

**Dados**:
- localStorage `cart` (JSON array)

---

## Checkout (/checkout)

**Componentes**:
- Resumo do pedido
- Formulário (nome, telefone)
- Validação de estoque
- Botão "Criar Pedido"

**Dados**:
- POST `/api/orders` - criar pedido
- GET `/api/products/{id}` - validar stock

---

## Confirmação (/pedido/:id)

**Componentes**:
- Resumo do pedido
- Dados do cliente
- Lista de itens
- Botão WhatsApp
- Voltar ao catálogo

**Dados**:
- GET `/api/orders/{id}` - detalhe

---

Próximo: [04-API-INTEGRATION.md](04-API-INTEGRATION.md)
