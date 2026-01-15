"""
Script para popular o banco de dados com dados de teste
"""
from app.database import SessionLocal, create_tables
from app.models.product import Product, Order, OrderItem


def seed_database():
    """Insere dados de teste no banco de dados"""
    # Criar todas as tabelas primeiro
    create_tables()
    
    db = SessionLocal()

    # Limpar dados existentes
    db.query(OrderItem).delete()
    db.query(Order).delete()
    db.query(Product).delete()

    # Criar produtos
    products = [
        Product(
            name="iPhone 14 Pro",
            description="Smartphone Apple iPhone 14 Pro com câmera avançada",
            price=5999.99,
            category="Eletrônicos",
            stock=10,
            image_url="https://via.placeholder.com/300?text=iPhone+14+Pro",
            is_active=True,
        ),
        Product(
            name="Samsung Galaxy S23",
            description="Smartphone Samsung Galaxy S23 Ultra com tela AMOLED",
            price=4999.99,
            category="Eletrônicos",
            stock=15,
            image_url="https://via.placeholder.com/300?text=Galaxy+S23",
            is_active=True,
        ),
        Product(
            name="AirPods Pro",
            description="Fones de ouvido sem fio com cancelamento de ruído",
            price=1999.99,
            category="Acessórios",
            stock=25,
            image_url="https://via.placeholder.com/300?text=AirPods+Pro",
            is_active=True,
        ),
        Product(
            name="iPad Air",
            description="Tablet Apple iPad Air 5ª geração com M1",
            price=3999.99,
            category="Eletrônicos",
            stock=8,
            image_url="https://via.placeholder.com/300?text=iPad+Air",
            is_active=True,
        ),
        Product(
            name="Apple Watch Series 9",
            description="Relógio inteligente com monitoramento de saúde",
            price=2499.99,
            category="Acessórios",
            stock=20,
            image_url="https://via.placeholder.com/300?text=Apple+Watch",
            is_active=True,
        ),
        Product(
            name="MacBook Air M2",
            description="Laptop Apple com chip M2 de alta performance",
            price=8999.99,
            category="Computadores",
            stock=5,
            image_url="https://via.placeholder.com/300?text=MacBook+Air",
            is_active=True,
        ),
        Product(
            name="Sony WH-1000XM5",
            description="Headphone premium com excelente qualidade de som",
            price=2299.99,
            category="Acessórios",
            stock=12,
            image_url="https://via.placeholder.com/300?text=Sony+Headphone",
            is_active=True,
        ),
        Product(
            name="Google Pixel 7 Pro",
            description="Smartphone Google Pixel com IA avançada",
            price=3999.99,
            category="Eletrônicos",
            stock=18,
            image_url="https://via.placeholder.com/300?text=Pixel+7+Pro",
            is_active=True,
        ),
    ]

    db.add_all(products)
    db.commit()

    print(f"✅ {len(products)} produtos adicionados ao banco de dados")

    # Criar um pedido de exemplo
    product1 = db.query(Product).filter(Product.name == "iPhone 14 Pro").first()
    product2 = db.query(Product).filter(Product.name == "AirPods Pro").first()

    order = Order(
        customer_name="João Silva",
        customer_phone="11987654321",
        customer_email="joao@example.com",
        status="pending",
        delivery_address="Rua das Flores, 123, São Paulo - SP",
        payment_method="credit_card",
        notes="Entregar após 18h",
    )

    item1 = OrderItem(
        product_id=product1.id,
        quantity=1,
        unit_price=product1.price,
        subtotal=product1.price,
    )

    item2 = OrderItem(
        product_id=product2.id,
        quantity=2,
        unit_price=product2.price,
        subtotal=product2.price * 2,
    )

    order.items.append(item1)
    order.items.append(item2)
    order.total_amount = item1.subtotal + item2.subtotal

    db.add(order)
    db.commit()

    print(f"✅ 1 pedido de exemplo adicionado ao banco de dados")


if __name__ == "__main__":
    seed_database()
    print("✅ Banco de dados populado com sucesso!")
