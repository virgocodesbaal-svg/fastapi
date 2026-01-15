# 📋 Especificações Técnicas

## Sobre o Projeto

E-commerce simples com:
- Catálogo de produtos
- Carrinho de compras
- Criação de pedidos
- Integração WhatsApp

---

## Plataforma

- **Navegador**: Chrome, Firefox, Safari (desktop + mobile)
- **Responsivo**: Mobile First (320px até 1920px)
- **Acessibilidade**: WCAG 2.1 AA

---

## Usuários

### 1. Cliente Anônimo
- Visualizar produtos
- Adicionar ao carrinho
- Criar pedido
- Gerar link WhatsApp

### 2. Admin (Futuro)
- Login
- Gerenciar produtos
- Ver pedidos
- Atualizar status

---

## Requisitos Funcionais

### Catálogo
- ✅ Listar produtos
- ✅ Filtrar por categoria
- ✅ Buscar por nome/preço
- ✅ Paginar resultados
- ✅ Visualizar detalhes

### Carrinho
- ✅ Adicionar produto
- ✅ Alterar quantidade
- ✅ Remover item
- ✅ Calcular total
- ✅ Persistir em localStorage

### Pedido
- ✅ Formulário com validação
- ✅ Cálculo automático de total
- ✅ Integração com WhatsApp
- ✅ Confirmação de pedido

---

## Requisitos Técnicos

- ✅ Sem autenticação inicial
- ✅ API em `http://localhost:8001`
- ✅ Múltiplos idiomas (PT/EN)
- ✅ Dark mode (opcional)
- ✅ Offline support (opcional)

---

## Performance

- Tempo de carregamento < 3s
- Lighthouse score > 80
- Bundle size < 500KB

---

Próximo: [02-COMPONENTS.md](02-COMPONENTS.md)
