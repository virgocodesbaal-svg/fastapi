# 🧩 Componentes

## Estrutura de Componentes

```
src/components/
├── Layout/
│   ├── Header.jsx
│   ├── Footer.jsx
│   ├── Navbar.jsx
│   └── Container.jsx
├── Product/
│   ├── ProductCard.jsx
│   ├── ProductList.jsx
│   ├── ProductDetail.jsx
│   └── ProductFilter.jsx
├── Cart/
│   ├── CartIcon.jsx
│   ├── CartDropdown.jsx
│   ├── CartItem.jsx
│   └── CartSummary.jsx
├── Order/
│   ├── OrderForm.jsx
│   ├── OrderConfirmation.jsx
│   └── OrderSummary.jsx
├── Common/
│   ├── Button.jsx
│   ├── Input.jsx
│   ├── Modal.jsx
│   ├── Loading.jsx
│   ├── Error.jsx
│   └── Alert.jsx
└── WhatsApp/
    └── WhatsAppButton.jsx
```

---

## Componentes Principais

### ProductCard
```javascript
<ProductCard
  id={1}
  name="Produto X"
  price={99.99}
  stock={10}
  category="Eletrônicos"
  onAddToCart={handleAdd}
/>
```

### ProductList
```javascript
<ProductList
  products={[]}
  loading={false}
  filter={{ category: "", search: "" }}
  onFilter={setFilter}
  onAddToCart={handleAdd}
/>
```

### CartItem
```javascript
<CartItem
  id={1}
  name="Produto"
  price={99.99}
  quantity={2}
  onUpdateQuantity={update}
  onRemove={remove}
/>
```

### OrderForm
```javascript
<OrderForm
  onSubmit={handleSubmit}
  cartItems={[]}
  total={299.97}
/>
```

### WhatsAppButton
```javascript
<WhatsAppButton
  phone="55999999999"
  message="Pedido confirmado!"
/>
```

---

## Props Comuns

- `loading`: boolean
- `error`: string | null
- `data`: array | object
- `onSubmit`: function
- `onChange`: function

---

Próximo: [03-PAGES.md](03-PAGES.md)
