# 📝 Formulários e Validação

## Validação de Checkout

```javascript
// Form fields
const formSchema = {
  customer_name: {
    required: true,
    minLength: 3,
    maxLength: 100,
    pattern: /^[a-záéíóúãõç\s]+$/i  // apenas letras
  },
  customer_phone: {
    required: true,
    pattern: /^\d{10,20}$/,  // 10-20 dígitos
    message: "Telefone deve ter 10-20 dígitos"
  }
}
```

---

## Validação com React Hook Form + Zod

```javascript
import { useForm } from 'react-hook-form'
import { z } from 'zod'
import { zodResolver } from '@hookform/resolvers/zod'

const orderSchema = z.object({
  customer_name: z
    .string()
    .min(3, 'Mínimo 3 caracteres')
    .max(100, 'Máximo 100 caracteres'),
  customer_phone: z
    .string()
    .regex(/^\d{10,20}$/, 'Telefone inválido (10-20 dígitos)')
})

function OrderForm() {
  const { register, handleSubmit, formState: { errors } } = useForm({
    resolver: zodResolver(orderSchema)
  })

  return (
    <form onSubmit={handleSubmit(onSubmit)}>
      <input
        {...register('customer_name')}
        placeholder="Nome completo"
      />
      {errors.customer_name && (
        <span className="text-red-600">{errors.customer_name.message}</span>
      )}
    </form>
  )
}
```

---

## Validação Frontend

```javascript
// Antes de enviar para API

const validateOrder = (formData, cartItems) => {
  const errors = {}

  // Nome
  if (!formData.customer_name?.trim()) {
    errors.customer_name = "Nome é obrigatório"
  } else if (formData.customer_name.length < 3) {
    errors.customer_name = "Mínimo 3 caracteres"
  }

  // Telefone
  if (!formData.customer_phone?.trim()) {
    errors.customer_phone = "Telefone é obrigatório"
  } else if (!/^\d{10,20}$/.test(formData.customer_phone)) {
    errors.customer_phone = "Telefone inválido"
  }

  // Carrinho
  if (!cartItems || cartItems.length === 0) {
    errors.cart = "Carrinho vazio"
  }

  return Object.keys(errors).length === 0 ? null : errors
}
```

---

## Validação de Stock

```javascript
// Antes de criar pedido, validar stock

const validateStock = async (items) => {
  for (const item of items) {
    const response = await fetch(`/api/products/${item.product_id}`)
    const product = await response.json()
    
    if (product.stock < item.quantity) {
      return {
        valid: false,
        message: `Estoque insuficiente: ${product.name}`
      }
    }
  }
  return { valid: true }
}
```

---

## Campos do Formulário de Pedido

### Campo: Nome Completo
```javascript
<input
  type="text"
  name="customer_name"
  placeholder="João Silva"
  required
  minLength={3}
  maxLength={100}
  pattern="[a-záéíóúãõçA-ZÁÉÍÓÚÃÕÇ\s]+"
/>
```

### Campo: Telefone
```javascript
<input
  type="tel"
  name="customer_phone"
  placeholder="5599999999"
  required
  pattern="\d{10,20}"
  maxLength={20}
/>
```

---

## Máscara de Telefone

```javascript
const formatPhone = (value) => {
  // Remove tudo que não é dígito
  const digits = value.replace(/\D/g, '')
  
  // Limita a 20 dígitos
  if (digits.length > 20) return value
  
  // Opção 1: +55 99999-9999
  if (digits.length <= 2) return `+${digits}`
  if (digits.length <= 7) return `+${digits.slice(0,2)} ${digits.slice(2)}`
  return `+${digits.slice(0,2)} ${digits.slice(2,7)}-${digits.slice(7,11)}`
}
```

---

## Tratamento de Erros da API

```javascript
const handleSubmitOrder = async (formData) => {
  try {
    const response = await fetch('/api/orders', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        customer_name: formData.customer_name,
        customer_phone: formData.customer_phone,
        items: cartItems.map(item => ({
          product_id: item.id,
          quantity: item.quantity
        }))
      })
    })

    if (!response.ok) {
      const error = await response.json()
      // Error 400: Estoque insuficiente
      // Error 422: Validação
      throw new Error(error.detail)
    }

    const order = await response.json()
    // Sucesso! Redirecionar para /pedido/:id
    
  } catch (error) {
    // Mostrar erro ao usuário
    showError(error.message)
  }
}
```

---

Próximo: [10-FEATURES.md](10-FEATURES.md)
