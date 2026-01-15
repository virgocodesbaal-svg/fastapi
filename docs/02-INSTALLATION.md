# 💾 Instalação Passo a Passo

## Pré-requisitos

✅ Python 3.9 ou superior  
✅ pip (gerenciador de pacotes Python)  
✅ Terminal/Console  
✅ Git (opcional)

## ✅ Verificar Instalação do Python

```bash
python3 --version
# Resultado esperado: Python 3.9.0 ou superior
```

## 📍 Localização do Projeto

```
/home/baal/Documents/projetos/fastapi/
```

## 🔧 Passo 1: Clonar/Preparar o Projeto

### Se você ainda não tem o projeto:
```bash
cd /home/baal/Documents/projetos
git clone <url-do-repositorio>
cd fastapi
```

### Se você já tem o projeto:
```bash
cd /home/baal/Documents/projetos/fastapi
```

## 🐍 Passo 2: Criar Ambiente Virtual

```bash
# Criar ambiente virtual
python3 -m venv venv

# Ativar (Linux/Mac)
source venv/bin/activate

# Ativar (Windows)
venv\Scripts\activate
```

✅ Você deve ver `(venv)` no início da linha do terminal

## 📦 Passo 3: Instalar Dependências

```bash
# Com venv ativado
pip install -r requirements.txt
```

### Dependências instaladas:
- FastAPI 0.104.1 - Framework web
- Uvicorn 0.24.0 - Servidor ASGI
- SQLAlchemy 2.0.23 - ORM
- Pydantic 2.5.0 - Validação

## 🗄️ Passo 4: Criar Banco de Dados

```bash
# Com venv ativado
python3 seed.py
```

✅ Isso irá:
- Criar arquivo `ecommerce.db`
- Criar 3 tabelas (products, orders, order_items)
- Inserir 8 produtos de teste
- Inserir 1 pedido de exemplo

## 🚀 Passo 5: Iniciar o Servidor

```bash
# Com venv ativado
python3 -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

✅ Resultado esperado:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

## 📖 Passo 6: Acessar a Documentação

### No navegador web:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## ✨ Verificação Final

### Testar se está funcionando:
```bash
# Em outro terminal, com venv ativado
curl http://localhost:8000/health

# Resposta esperada:
# {"status":"healthy","service":"e-commerce-api"}
```

---

## 🆘 Solução de Problemas

### Erro: "command not found: python3"
**Solução**: Instale Python 3.9+
```bash
# Linux (Ubuntu/Debian)
sudo apt-get install python3.9 python3-pip

# macOS
brew install python3
```

### Erro: "ModuleNotFoundError: No module named 'fastapi'"
**Solução**: Ative o venv e instale dependências
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Erro: "Address already in use"
**Solução**: Mude a porta
```bash
python3 -m uvicorn main:app --reload --port 8001
```

### Erro: "no such table: products"
**Solução**: Crie o banco de dados
```bash
python3 seed.py
```

---

## ✅ Checklist de Instalação

- [ ] Python 3.9+ instalado
- [ ] Projeto clonado/preparado
- [ ] Ambiente virtual criado
- [ ] Ambiente virtual ativado
- [ ] Dependências instaladas
- [ ] Banco de dados criado
- [ ] Servidor iniciado
- [ ] Documentação acessível

---

Próximo: [03-FIRST_RUN.md](03-FIRST_RUN.md)
