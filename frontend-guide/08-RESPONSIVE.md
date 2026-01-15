# 📱 Design Responsivo

## Breakpoints

```
Mobile:  < 640px (sm)
Tablet:  640px - 1024px (md, lg)
Desktop: > 1024px (xl, 2xl)
```

---

## Mobile First Approach

```javascript
// Começar com mobile, depois adicionar desktop
<div className="flex flex-col gap-4 md:gap-6 lg:grid lg:grid-cols-3">
  {/* mobile: 1 coluna, tablet: não muda, desktop: 3 colunas */}
</div>
```

---

## Layout Responsivo

### Header/Navbar
```javascript
// Mobile: ícone menu hamburger
// Desktop: menu horizontal

<nav className="flex justify-between items-center p-4">
  <div className="lg:hidden">
    {/* Botão menu mobile */}
  </div>
  <ul className="hidden lg:flex gap-4">
    {/* Menu desktop */}
  </ul>
</nav>
```

### Grid de Produtos

```javascript
// Mobile: 1 coluna
// Tablet: 2 colunas
// Desktop: 3-4 colunas

<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4">
  {products.map(product => (
    <ProductCard key={product.id} product={product} />
  ))}
</div>
```

### Carrinho
```javascript
// Mobile: coluna única
// Desktop: 2 colunas (itens + resumo)

<div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
  <div className="lg:col-span-2">
    {/* Lista de itens */}
  </div>
  <div className="lg:col-span-1">
    {/* Resumo */}
  </div>
</div>
```

---

## Imagens Responsivas

```javascript
<img 
  src="product.jpg"
  alt="Produto"
  className="w-full h-auto object-cover"
  srcSet="product-sm.jpg 640w, product-md.jpg 1024w, product-lg.jpg 1920w"
  sizes="(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 33vw"
/>
```

---

## Texto Responsivo

```javascript
// Tamanho dinâmico de fonte
<h1 className="text-2xl md:text-3xl lg:text-4xl font-bold">
  Título
</h1>

// Padding dinâmico
<div className="px-4 md:px-6 lg:px-8">
  Conteúdo
</div>
```

---

## Scroll Horizontal (para mobile)

```javascript
// Carrossel de categorias em mobile
<div className="overflow-x-auto md:overflow-visible">
  <div className="flex gap-2 md:gap-4">
    {categories.map(cat => (
      <button key={cat} className="whitespace-nowrap">
        {cat}
      </button>
    ))}
  </div>
</div>
```

---

## Touch vs Click

```javascript
// Touch-friendly buttons (mobile)
<button className="px-4 py-3 min-h-44">
  {/* min-height 44px para touch */}
</button>

// Hover apenas em desktop
<div className="hover:bg-gray-100 lg:cursor-pointer">
  {/* hover só aparece em desktop */}
</div>
```

---

Próximo: [09-FORMS.md](09-FORMS.md)
