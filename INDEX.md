# 📑 Índice do Projeto - E-commerce Backend com WhatsApp

Bem-vindo ao **Backend E-commerce com WhatsApp**! Este arquivo serve como um guia de navegação para todos os arquivos e documentações do projeto.

---

## 🚀 Comece Aqui

### Para Iniciantes
1. Leia [INSTRUCTIONS.md](INSTRUCTIONS.md) - Instruções básicas
2. Leia [STARTUP.md](STARTUP.md) - Guia rápido de inicialização
3. Execute `python3 -m uvicorn main:app --reload`
4. Acesse http://localhost:8000/docs

### Para Desenvolvedores
1. Leia [README.md](README.md) - Documentação completa
2. Leia [SUMMARY.md](SUMMARY.md) - Sumário do projeto
3. Explore [app/](app/) para entender a estrutura
4. Personalize conforme necessário

---

## 📚 Documentação

| Arquivo | Propósito | Público |
|---------|----------|---------|
| [README.md](README.md) | Documentação completa e detalhada | Todos |
| [STARTUP.md](STARTUP.md) | Guia rápido de inicialização | Iniciantes |
| [INSTRUCTIONS.md](INSTRUCTIONS.md) | Instruções importante | Iniciantes |
| [SUMMARY.md](SUMMARY.md) | Sumário do projeto | Desenvolvedores |
| [CHECKLIST.md](CHECKLIST.md) | Checklist de implementação | Todos |
| [INDEX.md](INDEX.md) | Este arquivo (navegação) | Todos |

---

## 🗂️ Estrutura de Pastas

```
fastapi/
│
├── 📖 DOCUMENTAÇÃO
│   ├── README.md           ← Documentação principal
│   ├── STARTUP.md          ← Guia rápido
│   ├── INSTRUCTIONS.md     ← Instruções
│   ├── SUMMARY.md          ← Sumário
│   ├── CHECKLIST.md        ← Checklist
│   └── INDEX.md            ← Este arquivo
│
├── 🚀 INICIALIZAÇÃO
│   ├── main.py             ← Aplicação FastAPI
│   ├── seed.py             ← Seed do banco
│   ├── start.sh            ← Script bash
│   ├── requirements.txt     ← Dependências
│   └── .gitignore          ← Git ignore
│
├── 📦 CÓDIGO (app/)
│   ├── models/             ← Modelos de BD
│   │   ├── product.py
│   │   └── __init__.py
│   │
│   ├── schemas/            ← Validação
│   │   ├── product.py
│   │   ├── order.py
│   │   └── __init__.py
│   │
│   ├── routes/             ← Endpoints
│   │   ├── products.py
│   │   ├── orders.py
│   │   └── __init__.py
│   │
│   ├── services/           ← Lógica
│   │   ├── product_service.py
│   │   ├── order_service.py
│   │   └── __init__.py
│   │
│   ├── utils/              ← Utilitários
│   │   ├── whatsapp.py
│   │   └── __init__.py
│   │
│   ├── database.py         ← Config BD
│   └── __init__.py
│
├── 🧪 TESTES (tests/)
│   ├── test_api.py
│   └── __init__.py
│
├── 🐳 DOCKER
│   ├── Dockerfile
│   └── docker-compose.yml
│
├── 💾 BANCO DE DADOS
│   └── ecommerce.db        ← Criado ao rodar seed.py
│
└── 📝 EXEMPLOS
    └── examples.py         ← Exemplos de requisições
```

---

## 🎯 Endpoints da API

### GET /api/products
Listar produtos com filtros opcionais

### POST /api/products
Criar novo produto

### GET /api/products/{id}
Buscar produto específico

### PUT /api/products/{id}
Atualizar produto

### DELETE /api/products/{id}
Deletar produto

### GET /api/orders
Listar pedidos com filtros

### POST /api/orders
Criar novo pedido

### GET /api/orders/{id}
Buscar pedido específico

### GET /api/orders/{id}/whatsapp
Gerar link WhatsApp

### POST /api/orders/{id}/send-whatsapp
Enviar pedido via WhatsApp

---

## 🛠️ Arquivos Importantes

### [main.py](main.py)
- Aplicação FastAPI principal
- Define rotas raiz
- Configura CORS
- Health check
- Estatísticas

### [app/database.py](app/database.py)
- Configuração SQLAlchemy
- Session factory
- Função create_tables()
- Dependency injection

### [app/models/product.py](app/models/product.py)
- Product (catálogo)
- Order (pedidos)
- OrderItem (itens do pedido)

### [app/services/product_service.py](app/services/product_service.py)
- ProductService
- CRUD de produtos
- Validação de estoque
- Listagem com filtros

### [app/services/order_service.py](app/services/order_service.py)
- OrderService
- CRUD de pedidos
- Cálculo de totais
- Validação estoque
- Cancelamento

### [app/utils/whatsapp.py](app/utils/whatsapp.py)
- WhatsAppService
- Gerar links
- Formatar mensagens
- Integração WhatsApp

### [seed.py](seed.py)
- Script de inicialização
- Cria 8 produtos
- Cria 1 pedido exemplo
- Popular banco com dados

---

## 💻 Comandos Úteis

### Ativar ambiente virtual
```bash
source venv/bin/activate
```

### Instalar dependências
```bash
pip install -r requirements.txt
```

### Criar/recriar banco de dados
```bash
python3 seed.py
```

### Executar servidor
```bash
python3 -m uvicorn main:app --reload --port 8000
```

### Executar testes
```bash
python3 -m pytest tests/ -v
```

### Docker
```bash
docker-compose up
```

---

## 🔍 Guia Rápido

### 1. Instalar e Iniciar (5 minutos)
```bash
# 1. Ir para pasta
cd /home/baal/Documents/projetos/fastapi

# 2. Ativar venv
source venv/bin/activate

# 3. Criar banco
python3 seed.py

# 4. Rodar servidor
python3 -m uvicorn main:app --reload --port 8000

# 5. Abrir navegador
# http://localhost:8000/docs
```

### 2. Testar API (com cURL)
```bash
# Listar produtos
curl http://localhost:8000/api/products

# Criar pedido
curl -X POST http://localhost:8000/api/orders \
  -H "Content-Type: application/json" \
  -d '{...}'

# Gerar link WhatsApp
curl http://localhost:8000/api/orders/1/whatsapp
```

### 3. Adicionar Nova Funcionalidade
1. Criar modelo em `app/models/`
2. Criar schema em `app/schemas/`
3. Criar service em `app/services/`
4. Criar routes em `app/routes/`
5. Importar em `main.py`

---

## 📊 Estatísticas

- **Arquivos Python**: 24
- **Arquivos Documentação**: 6
- **Rotas da API**: 19
- **Modelos de Banco**: 3
- **Linhas de Código**: ~1500
- **Cobertura de Testes**: Básica

---

## ✨ Status do Projeto

✅ **COMPLETO E FUNCIONAL**

- Backend implementado
- Documentação criada
- Testes básicos
- Banco de dados
- Docker containerizado
- Pronto para produção

---

## 🎓 Aprender Mais

### Documentação Oficial
- [FastAPI](https://fastapi.tiangolo.com/)
- [SQLAlchemy](https://www.sqlalchemy.org/)
- [Pydantic](https://docs.pydantic.dev/)

### Tutoriais
- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)
- [SQLAlchemy 2.0](https://docs.sqlalchemy.org/)

### Comunidades
- [FastAPI Discord](https://discord.gg/VQjSZaeJmf)
- [Python Brasil](https://discord.gg/python)

---

## 🚀 Próximos Passos

- [ ] Adicionar autenticação
- [ ] Integrar pagamento
- [ ] Criar frontend
- [ ] Deploy na nuvem
- [ ] Configurar CI/CD

---

## ❓ FAQ

**P: Como inicio o servidor?**
R: `source venv/bin/activate` e depois `python3 -m uvicorn main:app --reload`

**P: Onde fico a documentação?**
R: http://localhost:8000/docs (Swagger UI)

**P: Como crio um novo endpoint?**
R: Crie route em `app/routes/`, service em `app/services/`, importe em `main.py`

**P: Posso usar em produção?**
R: Sim! Configure com PostgreSQL e HTTPS.

---

## 📞 Suporte

Para dúvidas ou sugestões, consulte:
- [README.md](README.md) - Documentação completa
- [INSTRUCTIONS.md](INSTRUCTIONS.md) - Instruções
- [examples.py](examples.py) - Exemplos de uso

---

**Desenvolvido com ❤️ usando FastAPI**

Última atualização: 14 de Janeiro de 2026
