# 📡 Integração com API

## Base URL

```javascript
const API_BASE_URL = "http://localhost:8001"
```

---

## Endpoints

### Produtos

**GET /api/products**
```javascript
// Listar produtos com filtros
fetch("http://localhost:8001/api/products?skip=0&limit=10")
  .then(r => r.json())
  .then(data => console.log(data))

// Resposta
[
  {
    id: 1,
    name: "Produto X",
    price: 99.99,
    stock: 10,
    category: "Eletrônicos",
    description: "...",
    created_at: "2026-01-14T10:00:00"
  }
]
```

**GET /api/products/{id}**
```javascript
fetch("http://localhost:8001/api/products/1")
  .then(r => r.json())

// Resposta: objeto Product
```

**GET /api/products/category/{category}**
```javascript
fetch("http://localhost:8001/api/products/category/Eletrônicos")
  .then(r => r.json())

// Resposta: array de produtos
```

---

### Pedidos

**POST /api/orders**
```javascript
const order = {
  customer_name: "João Silva",
  customer_phone: "5599999999",
  items: [
    {
      product_id: 1,
      quantity: 2
    },
    {
      product_id: 3,
      quantity: 1
    }
  ]
}

fetch("http://localhost:8001/api/orders", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify(order)
})
  .then(r => r.json())

// Resposta
{
  id: 1,
  customer_name: "João Silva",
  customer_phone: "5599999999",
  status: "pending",
  total_amount: 299.97,
  items: [...]
}
```

**GET /api/orders/{id}**
```javascript
fetch("http://localhost:8001/api/orders/1")
  .then(r => r.json())

// Resposta: objeto Order com items
```

---

## Axios Service

```javascript
// services/api.js
import axios from 'axios'

const api = axios.create({
  baseURL: 'http://localhost:8001',
  timeout: 5000
})

export const productAPI = {
  getAll: (skip = 0, limit = 10) =>
    api.get('/api/products', { params: { skip, limit } }),
  getById: (id) =>
    api.get(`/api/products/${id}`),
  getByCategory: (category) =>
    api.get(`/api/products/category/${category}`)
}

export const orderAPI = {
  create: (orderData) =>
    api.post('/api/orders', orderData),
  getById: (id) =>
    api.get(`/api/orders/${id}`)
}

export default api
```

---

## Error Handling

```javascript
try {
  const response = await fetch(url)
  if (!response.ok) {
    throw new Error(`HTTP ${response.status}`)
  }
  return await response.json()
} catch (error) {
  console.error('API Error:', error)
  // Mostrar toast/modal de erro
}
```

---

Próximo: [05-STATE-MANAGEMENT.md](05-STATE-MANAGEMENT.md)
