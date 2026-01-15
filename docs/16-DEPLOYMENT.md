# 🚀 Deployment - Deploy em Produção

## Opções de Deploy

### 1. Heroku
```bash
git push heroku main
```

### 2. AWS EC2
```bash
# SSH na instância
ssh -i key.pem ubuntu@instance-ip

# Instalar Python
sudo apt install python3-pip

# Clonar projeto
git clone ...

# Instalar e rodar
pip install -r requirements.txt
python3 -m uvicorn main:app --host 0.0.0.0 --port 8000
```

### 3. DigitalOcean
Similar ao AWS EC2

### 4. PythonAnywhere
- Fazer upload de código
- Configurar WSGI
- Ativar aplicação

---

## Checklist de Produção

- [ ] DEBUG = False
- [ ] Database = PostgreSQL (não SQLite)
- [ ] HTTPS/SSL configurado
- [ ] Backup do banco
- [ ] Logging configurado
- [ ] Variáveis de ambiente
- [ ] Rate limiting
- [ ] CORS ajustado

---

## Configuração de Produção

```python
# .env.production
DEBUG=False
DATABASE_URL=postgresql://user:pass@host/db
API_KEY=sua-chave-secreta
ALLOWED_HOSTS=seu-dominio.com
```

---

Próximo: [17-PERFORMANCE.md](17-PERFORMANCE.md)
