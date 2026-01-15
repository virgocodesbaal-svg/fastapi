# 🎨 Design System

## Paleta de Cores

```
Primary:     #3B82F6 (Azul)
Secondary:   #8B5CF6 (Roxo)
Success:     #10B981 (Verde)
Warning:     #F59E0B (Amarelo)
Danger:      #EF4444 (Vermelho)
Dark:        #1F2937 (Cinza Escuro)
Light:       #F3F4F6 (Cinza Claro)
White:       #FFFFFF
Black:       #000000
```

---

## Tipografia

```
Font Family: Inter, -apple-system, sans-serif

Sizes:
- h1: 32px (bold)
- h2: 28px (bold)
- h3: 24px (bold)
- h4: 20px (semibold)
- body: 16px (regular)
- small: 14px (regular)
- tiny: 12px (regular)

Line Height: 1.5
```

---

## Spacing (8px base)

```
xs:  4px
sm:  8px
md:  16px
lg:  24px
xl:  32px
2xl: 48px
```

---

## Componentes Base

### Button
```javascript
// Primary
<button className="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700">
  Adicionar ao Carrinho
</button>

// Secondary
<button className="border border-blue-600 text-blue-600 px-4 py-2 rounded-lg hover:bg-blue-50">
  Cancelar
</button>

// Danger
<button className="bg-red-600 text-white px-4 py-2 rounded-lg hover:bg-red-700">
  Deletar
</button>
```

### Input
```javascript
<input 
  type="text"
  className="border border-gray-300 rounded-lg px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
  placeholder="Nome completo"
/>
```

### Card
```javascript
<div className="bg-white rounded-lg shadow-md p-6">
  Conteúdo
</div>
```

### Alert
```javascript
// Success
<div className="bg-green-100 border border-green-400 text-green-700 px-4 py-3 rounded">
  ✓ Produto adicionado!
</div>

// Error
<div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded">
  ✗ Erro ao carregar
</div>
```

---

## Sombras

```
sm: 0 1px 2px 0 rgba(0,0,0,0.05)
md: 0 4px 6px -1px rgba(0,0,0,0.1)
lg: 0 10px 15px -3px rgba(0,0,0,0.1)
```

---

## Border Radius

```
sm: 4px
md: 8px
lg: 12px
full: 9999px
```

---

## Tailwind CSS Config (recomendado)

```javascript
// tailwind.config.js
module.exports = {
  theme: {
    colors: {
      primary: '#3B82F6',
      secondary: '#8B5CF6',
      success: '#10B981',
      danger: '#EF4444',
      // ...
    },
    spacing: {
      xs: '4px',
      sm: '8px',
      md: '16px',
      lg: '24px',
      xl: '32px',
    }
  }
}
```

---

Próximo: [08-RESPONSIVE.md](08-RESPONSIVE.md)
