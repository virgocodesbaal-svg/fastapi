# 🗂️ Gerenciamento de Estado

## Opção 1: Context API + useReducer

```javascript
// contexts/AppContext.js
const initialState = {
  cart: [],
  products: [],
  loading: false,
  error: null
}

function appReducer(state, action) {
  switch(action.type) {
    case 'SET_PRODUCTS':
      return { ...state, products: action.payload }
    case 'ADD_TO_CART':
      return { ...state, cart: [...state.cart, action.payload] }
    case 'REMOVE_FROM_CART':
      return { 
        ...state, 
        cart: state.cart.filter(item => item.id !== action.payload)
      }
    case 'CLEAR_CART':
      return { ...state, cart: [] }
    default:
      return state
  }
}

export const AppProvider = ({ children }) => {
  const [state, dispatch] = useReducer(appReducer, initialState)
  
  return (
    <AppContext.Provider value={{ state, dispatch }}>
      {children}
    </AppContext.Provider>
  )
}
```

---

## Opção 2: Zustand (Recomendado)

```javascript
// stores/appStore.js
import { create } from 'zustand'

export const useAppStore = create((set) => ({
  // State
  cart: [],
  products: [],
  loading: false,
  
  // Actions
  setProducts: (products) => set({ products }),
  
  addToCart: (product) => set(state => ({
    cart: [...state.cart, product]
  })),
  
  removeFromCart: (id) => set(state => ({
    cart: state.cart.filter(item => item.id !== id)
  })),
  
  clearCart: () => set({ cart: [] }),
  
  updateCartItem: (id, quantity) => set(state => ({
    cart: state.cart.map(item =>
      item.id === id ? { ...item, quantity } : item
    )
  }))
}))
```

---

## Estado do Carrinho (localStorage)

```javascript
// hooks/useCart.js
export function useCart() {
  const [cart, setCart] = useState([])
  
  // Carregar do localStorage
  useEffect(() => {
    const saved = localStorage.getItem('cart')
    if (saved) setCart(JSON.parse(saved))
  }, [])
  
  // Salvar no localStorage
  const saveCart = (newCart) => {
    setCart(newCart)
    localStorage.setItem('cart', JSON.stringify(newCart))
  }
  
  const addToCart = (product) => {
    const exists = cart.find(item => item.id === product.id)
    if (exists) {
      saveCart(cart.map(item =>
        item.id === product.id
          ? { ...item, quantity: item.quantity + 1 }
          : item
      ))
    } else {
      saveCart([...cart, { ...product, quantity: 1 }])
    }
  }
  
  return { cart, addToCart, removeFromCart: (id) => 
    saveCart(cart.filter(item => item.id !== id))
  }
}
```

---

## Estrutura Recomendada

```
src/
├── stores/           (Zustand)
│   ├── appStore.js
│   └── cartStore.js
├── hooks/            (Custom hooks)
│   ├── useCart.js
│   ├── useProducts.js
│   └── useOrder.js
├── services/         (API calls)
│   ├── api.js
│   ├── productService.js
│   └── orderService.js
└── contexts/         (Context API - se usar)
    └── AppContext.js
```

---

Próximo: [06-USER-FLOWS.md](06-USER-FLOWS.md)
