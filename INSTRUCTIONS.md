# ⚠️ Instruções Importantes para Usar o Projeto

## 🔴 IMPORTANTE: SEMPRE ATIVAR O AMBIENTE VIRTUAL!

Antes de executar QUALQUER comando Python, você DEVE ativar o ambiente virtual:

```bash
cd /home/baal/Documents/projetos/fastapi
source venv/bin/activate
```

Quando o venv está ativado, você verá `(venv)` no início da linha do terminal:
```
(venv) user@computer:~/Documents/projetos/fastapi$
```

---

## 📋 Passo a Passo para Iniciar

### 1. Navegue para a pasta do projeto
```bash
cd /home/baal/Documents/projetos/fastapi
```

### 2. Ative o ambiente virtual
```bash
source venv/bin/activate
```
✅ Agora você deve ver `(venv)` no terminal

### 3. Inicie o servidor
```bash
python3 -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 4. Abra o navegador
```
http://localhost:8000/docs
```

---

## 🚀 Comandos Rápidos (COM VENV ATIVADO!)

```bash
# Listar produtos
curl http://localhost:8000/api/products

# Criar um novo produto
curl -X POST http://localhost:8000/api/products \
  -H "Content-Type: application/json" \
  -d '{"name":"Novo Produto","price":99.99,"stock":10,"category":"Teste"}'

# Listar pedidos
curl http://localhost:8000/api/orders

# Gerar link WhatsApp para pedido
curl http://localhost:8000/api/orders/1/whatsapp

# Verificar saúde da API
curl http://localhost:8000/health
```

---

## 🔧 Solução de Problemas

### Problema: "command not found: uvicorn"
**Solução**: Ative o venv primeiro!
```bash
source venv/bin/activate
```

### Problema: "Address already in use"
**Solução**: Use uma porta diferente
```bash
python3 -m uvicorn main:app --reload --port 8001
```

### Problema: "No module named 'fastapi'"
**Solução**: Ative o venv primeiro e instale dependências
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Problema: "no such table: products"
**Solução**: Repopule o banco de dados
```bash
source venv/bin/activate
rm -f ecommerce.db
python3 seed.py
```

---

## 📚 Documentação Disponível

| Arquivo | Conteúdo |
|---------|----------|
| [README.md](README.md) | Documentação completa e detalhada |
| [STARTUP.md](STARTUP.md) | Guia rápido de inicialização |
| [SUMMARY.md](SUMMARY.md) | Sumário do projeto |
| [CHECKLIST.md](CHECKLIST.md) | Checklist de implementação |
| Este arquivo | Instruções importantes |

---

## 🎯 Estrutura de Pastas

```
fastapi/
├── app/                  # Código principal da aplicação
│   ├── models/          # Modelos de banco de dados
│   ├── schemas/         # Validação com Pydantic
│   ├── routes/          # Endpoints da API
│   ├── services/        # Lógica de negócio
│   ├── utils/           # Utilitários (WhatsApp, etc)
│   └── database.py      # Configuração do BD
├── tests/               # Testes da API
├── main.py              # Aplicação FastAPI
├── seed.py              # Script para popular BD
├── start.sh             # Script bash para iniciar
├── Dockerfile           # Container Docker
├── docker-compose.yml   # Orquestração Docker
├── requirements.txt     # Dependências
└── venv/                # Ambiente virtual (NÃO COMMITAR!)
```

---

## 💾 Banco de Dados

### Arquivo do Banco
```
ecommerce.db
```

Localizado na raiz do projeto. Criado automaticamente pelo `seed.py`.

### Dados de Teste
Quando você executa `python3 seed.py`:
- ✅ 8 produtos são criados
- ✅ 1 pedido de exemplo é criado
- ✅ Estoque é populado

---

## 🔐 Informações Sensíveis

### Número WhatsApp (CUSTOMIZE!)
No arquivo `app/utils/whatsapp.py`:
```python
DEFAULT_PHONE = "5511999999999"  # Substitua pelo seu número!
```

### Banco de Dados
Usar SQLite é ótimo para desenvolvimento, mas para produção use:
- PostgreSQL
- MySQL
- MariaDB

---

## 📱 Testando WhatsApp

### Como funciona:
1. Crie um pedido: `POST /api/orders`
2. Obtenha o link: `GET /api/orders/{id}/whatsapp`
3. Clique no link para abrir WhatsApp
4. Mensagem é pré-preenchida com o resumo do pedido

### Exemplo de Link Gerado:
```
https://wa.me/5511987654321?text=🛒%20*RESUMO%20DO%20PEDIDO%20%231*%0A...
```

---

## 🧪 Testando a API

### Com Swagger UI (Recomendado)
1. Inicie o servidor
2. Abra: http://localhost:8000/docs
3. Teste todos os endpoints lá

### Com cURL
```bash
# Teste simples
curl http://localhost:8000/health

# Criar produto
curl -X POST http://localhost:8000/api/products \
  -H "Content-Type: application/json" \
  -d '{"name":"Test","price":10.0,"stock":5}'
```

### Com Python
```python
import requests

response = requests.get('http://localhost:8000/api/products')
print(response.json())
```

---

## 🔄 Ciclo de Desenvolvimento

```
1. Ativar venv: source venv/bin/activate
2. Fazer alterações no código
3. Servidor recarrega automaticamente (--reload)
4. Testar em http://localhost:8000/docs
5. Repetir
```

---

## 🚀 Deployment

### Para Heroku:
```bash
git push heroku main
```

### Para AWS:
```bash
eb deploy
```

### Para Docker:
```bash
docker-compose up --build
```

---

## ✨ Boas Práticas

### Ao Trabalhar no Projeto:
- ✅ SEMPRE ativar o venv antes de qualquer comando
- ✅ Usar `python3` explicitamente (não apenas `python`)
- ✅ Instalar novos pacotes com `pip` (com venv ativado)
- ✅ Atualizar `requirements.txt` após instalar pacotes
- ✅ Usar `python3 -m` para executar módulos

### Ao Adicionar Código:
- ✅ Adicionar type hints
- ✅ Adicionar docstrings
- ✅ Seguir PEP 8
- ✅ Usar nomes descritivos
- ✅ Comentar código complexo

---

## 📖 Recursos Úteis

### Documentação Oficial
- FastAPI: https://fastapi.tiangolo.com/
- SQLAlchemy: https://www.sqlalchemy.org/
- Pydantic: https://docs.pydantic.dev/

### Tutoriais
- FastAPI Tutorial: https://fastapi.tiangolo.com/tutorial/
- SQLAlchemy Tutorial: https://docs.sqlalchemy.org/

### Comunidades
- FastAPI Discord: https://discord.gg/VQjSZaeJmf
- Python Brasil: https://discord.gg/python

---

## 🎓 Próximas Aprendizagens

Após dominar este projeto, explore:
1. **Autenticação**: JWT, OAuth2
2. **Banco de Dados**: PostgreSQL, migrations
3. **Cache**: Redis
4. **Testes**: pytest avançado
5. **CI/CD**: GitHub Actions
6. **Cloud**: Heroku, AWS, GCP

---

## 📞 Checklist Rápido

- [ ] Ativei o venv? (`source venv/bin/activate`)
- [ ] Estou na pasta certa? (`/home/baal/Documents/projetos/fastapi`)
- [ ] Instalei dependências? (`pip install -r requirements.txt`)
- [ ] Populei o banco? (`python3 seed.py`)
- [ ] Servidor rodando? (`python3 -m uvicorn main:app --reload`)
- [ ] Posso acessar? (`http://localhost:8000/docs`)

---

**Lembre-se: Sempre ativar o venv! 🐍**

```bash
source venv/bin/activate
```

---

Última atualização: 14 de Janeiro de 2026
