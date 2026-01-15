# 🐳 Docker - Containerização

## Dockerfile

```dockerfile
FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
RUN python3 seed.py

EXPOSE 8000
CMD ["python3", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

---

## Docker Compose

```yaml
version: '3.8'

services:
  api:
    build: .
    ports:
      - "8000:8000"
    volumes:
      - ./ecommerce.db:/app/ecommerce.db
    command: python3 -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

---

## Build e Execute

```bash
# Build
docker build -t ecommerce .

# Run
docker run -p 8000:8000 ecommerce

# Com compose
docker-compose up
```

---

## Benefícios

✅ Ambiente isolado  
✅ Fácil deployment  
✅ Reproduzível  
✅ Escalável  

---

Próximo: [16-DEPLOYMENT.md](16-DEPLOYMENT.md)
