# ⭐ Funcionalidades Principais

## 1. Listagem de Produtos ✅

**Descrição**: Carregar e exibir todos os produtos da API

**Implementação**:
```javascript
useEffect(() => {
  fetch('/api/products?skip=0&limit=20')
    .then(r => r.json())
    .then(data => setProducts(data))
}, [])
```

**Critérios de Aceitação**:
- [ ] Carrega automaticamente ao abrir /produtos
- [ ] Exibe grid responsivo
- [ ] Mostra nome, preço, categoria
- [ ] Tem loading state

---

## 2. Busca por Categoria ✅

**Descrição**: Filtrar produtos por categoria

**Implementação**:
```javascript
const [category, setCategory] = useState('')

const handleFilter = (cat) => {
  setCategory(cat)
  const url = cat 
    ? `/api/products/category/${cat}`
    : '/api/products'
  fetch(url).then(r => r.json()).then(setProducts)
}
```

**Critérios**:
- [ ] Mostra botões de categorias
- [ ] Atualiza lista ao clicar
- [ ] Tem "Ver Todos" para limpar filtro
- [ ] Preserva scroll

---

## 3. Busca por Nome ✅

**Descrição**: Filtrar produtos por termo de busca

**Implementação**:
```javascript
const handleSearch = (term) => {
  const filtered = products.filter(p =>
    p.name.toLowerCase().includes(term.toLowerCase())
  )
  setSearchResults(filtered)
}
```

**Critérios**:
- [ ] Campo de busca visível
- [ ] Filtra em tempo real (debounce)
- [ ] Mostra "Nenhum resultado"
- [ ] Case-insensitive

---

## 4. Carrinho Persistente ✅

**Descrição**: Salvar carrinho em localStorage

**Implementação**:
```javascript
const [cart, setCart] = useState(() => {
  const saved = localStorage.getItem('cart')
  return saved ? JSON.parse(saved) : []
})

const updateCart = (newCart) => {
  setCart(newCart)
  localStorage.setItem('cart', JSON.stringify(newCart))
}
```

**Critérios**:
- [ ] Salva automaticamente
- [ ] Persiste após reload
- [ ] Mostra quantidade no ícone
- [ ] Limpa após pedido

---

## 5. Gestão de Carrinho ✅

**Funcionalidades**:
- Adicionar produto
- Alterar quantidade
- Remover item
- Limpar tudo
- Calcular subtotal

**Implementação**:
```javascript
const addToCart = (product) => {
  const exists = cart.find(p => p.id === product.id)
  if (exists) {
    updateCart(cart.map(p =>
      p.id === product.id
        ? { ...p, quantity: p.quantity + 1 }
        : p
    ))
  } else {
    updateCart([...cart, { ...product, quantity: 1 }])
  }
}
```

---

## 6. Criação de Pedido ✅

**Fluxo**:
1. Usuario vai para /checkout
2. Preenche nome e telefone
3. Confirma pedido
4. API cria pedido
5. Redireciona para confirmação

**Implementação**:
```javascript
const createOrder = async (customerName, customerPhone) => {
  const response = await fetch('/api/orders', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      customer_name: customerName,
      customer_phone: customerPhone,
      items: cart.map(item => ({
        product_id: item.id,
        quantity: item.quantity
      }))
    })
  })
  
  const order = await response.json()
  return order
}
```

---

## 7. Integração WhatsApp ✅

**Descrição**: Gerar link WhatsApp com pedido pré-preenchido

**Implementação**:
```javascript
const generateWhatsAppLink = (order) => {
  const message = `
Olá! Gostaria de confirmar meu pedido:

Pedido #${order.id}
Cliente: ${order.customer_name}

📦 Itens:
${order.items.map(item => 
  `- ${item.product_name} (${item.quantity}x) = R$ ${item.subtotal}`
).join('\n')}

💰 Total: R$ ${order.total_amount}
  `.trim()
  
  const encoded = encodeURIComponent(message)
  const phone = order.customer_phone.replace(/\D/g, '')
  
  return `https://wa.me/${phone}?text=${encoded}`
}
```

**Critérios**:
- [ ] Botão visível em confirmação
- [ ] Abre WhatsApp ao clicar
- [ ] Mensagem formatada
- [ ] Telefone válido

---

## 8. Validação de Stock ✅

**Descrição**: Verificar estoque antes de criar pedido

**Onde ocorre**:
- Backend: reduz stock ao criar pedido
- Frontend: valida antes de enviar

---

## 9. Paginação (Opcional)

```javascript
const [page, setPage] = useState(1)
const perPage = 12

const handleNextPage = () => {
  const skip = (page) * perPage
  fetch(`/api/products?skip=${skip}&limit=${perPage}`)
    .then(r => r.json())
    .then(setProducts)
  setPage(page + 1)
}
```

---

## 10. Dark Mode (Opcional)

```javascript
const [isDark, setIsDark] = useState(false)

return (
  <div className={isDark ? 'dark' : ''}>
    <button onClick={() => setIsDark(!isDark)}>
      🌙 / ☀️
    </button>
  </div>
)
```

---

## Checklist de Implementação

- [ ] Home page com destaque
- [ ] Listagem de produtos
- [ ] Filtro por categoria
- [ ] Busca por nome
- [ ] Página de detalhes
- [ ] Adicionar ao carrinho
- [ ] Página do carrinho
- [ ] Editar quantidades
- [ ] Checkout com formulário
- [ ] Criar pedido
- [ ] Página de confirmação
- [ ] Botão WhatsApp
- [ ] Design responsivo
- [ ] Loading states
- [ ] Error handling

---

**Fim do Guia Frontend**

Comece por: [01-SPECIFICATIONS.md](01-SPECIFICATIONS.md)
