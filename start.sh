#!/bin/bash
# Script para iniciar o servidor da API E-commerce

echo "🚀 Iniciando API E-commerce..."
echo ""

# Ativar ambiente virtual
echo "📦 Ativando ambiente virtual..."
source venv/bin/activate

# Instalar/atualizar dependências
echo "📥 Verificando dependências..."
pip install -r requirements.txt -q

# Criar banco de dados se não existir
if [ ! -f "ecommerce.db" ]; then
    echo "🗄️ Criando banco de dados..."
    python3 seed.py
fi

# Iniciar o servidor
echo ""
echo "✅ Iniciando servidor FastAPI..."
echo "📍 Acesse: http://localhost:8000"
echo "📚 Documentação: http://localhost:8000/docs"
echo ""

python3 -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
