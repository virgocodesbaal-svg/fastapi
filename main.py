from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import create_tables
from app.routes import products_router, orders_router

# Criar tabelas no banco de dados
create_tables()

# Inicializar a aplicação
app = FastAPI(
    title="E-Commerce API",
    description="Backend de e-commerce com integração WhatsApp",
    version="1.0.0",
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Rotas
app.include_router(products_router)
app.include_router(orders_router)


@app.get("/")
def root():
    """Endpoint raiz da API"""
    return {
        "name": "E-Commerce API",
        "version": "1.0.0",
        "description": "Backend de e-commerce com integração WhatsApp",
        "endpoints": {
            "products": "/api/products",
            "orders": "/api/orders",
            "docs": "/docs",
        },
    }


@app.get("/health")
def health_check():
    """Verifica a saúde da aplicação"""
    return {"status": "healthy", "service": "e-commerce-api"}


@app.get("/api/stats")
def get_api_stats():
    """Retorna estatísticas da API"""
    return {
        "api": "E-Commerce API",
        "version": "1.0.0",
        "status": "operational",
    }
