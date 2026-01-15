from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.product import Order, OrderItem, Product
from app.schemas.order import OrderCreate, OrderUpdate, OrderResponse
from app.services.product_service import ProductService
from typing import List, Optional


class OrderService:
    @staticmethod
    def create_order(db: Session, order: OrderCreate) -> Optional[Order]:
        """Cria um novo pedido com validação de estoque"""
        # Validar estoque para todos os itens
        for item in order.items:
            if not ProductService.check_stock(db, item.product_id, item.quantity):
                return None

        # Criar pedido
        db_order = Order(
            customer_name=order.customer_name,
            customer_phone=order.customer_phone,
            customer_email=order.customer_email,
            payment_method=order.payment_method,
            delivery_address=order.delivery_address,
            notes=order.notes,
            status="pending",
        )

        total_amount = 0.0

        # Criar itens do pedido
        for item in order.items:
            product = ProductService.get_product(db, item.product_id)
            if not product:
                return None

            subtotal = product.price * item.quantity
            order_item = OrderItem(
                product_id=item.product_id,
                quantity=item.quantity,
                unit_price=product.price,
                subtotal=subtotal,
            )
            db_order.items.append(order_item)
            total_amount += subtotal

            # Reduzir estoque
            ProductService.reduce_stock(db, item.product_id, item.quantity)

        db_order.total_amount = total_amount
        db.add(db_order)
        db.commit()
        db.refresh(db_order)
        return db_order

    @staticmethod
    def get_order(db: Session, order_id: int) -> Optional[Order]:
        """Busca um pedido por ID"""
        return db.query(Order).filter(Order.id == order_id).first()

    @staticmethod
    def get_orders(
        db: Session,
        skip: int = 0,
        limit: int = 100,
        status: Optional[str] = None,
        customer_phone: Optional[str] = None,
    ) -> List[Order]:
        """Lista pedidos com filtros opcionais"""
        query = db.query(Order)

        if status:
            query = query.filter(Order.status == status)

        if customer_phone:
            query = query.filter(Order.customer_phone.contains(customer_phone))

        return query.order_by(Order.created_at.desc()).offset(skip).limit(limit).all()

    @staticmethod
    def update_order(db: Session, order_id: int, order_update: OrderUpdate) -> Optional[Order]:
        """Atualiza um pedido"""
        db_order = db.query(Order).filter(Order.id == order_id).first()
        if not db_order:
            return None

        update_data = order_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_order, field, value)

        db.add(db_order)
        db.commit()
        db.refresh(db_order)
        return db_order

    @staticmethod
    def cancel_order(db: Session, order_id: int) -> bool:
        """Cancela um pedido e devolve o estoque"""
        db_order = db.query(Order).filter(Order.id == order_id).first()
        if not db_order or db_order.status == "delivered":
            return False

        # Devolver estoque
        for item in db_order.items:
            product = ProductService.get_product(db, item.product_id)
            if product:
                product.stock += item.quantity
                db.add(product)

        db_order.status = "cancelled"
        db.add(db_order)
        db.commit()
        return True

    @staticmethod
    def get_order_summary(db: Session, order_id: int) -> dict:
        """Retorna um resumo do pedido para enviar via WhatsApp"""
        db_order = db.query(Order).filter(Order.id == order_id).first()
        if not db_order:
            return {}

        summary = f"""
🛒 *RESUMO DO PEDIDO #{db_order.id}*

👤 *Cliente:* {db_order.customer_name}
📞 *Telefone:* {db_order.customer_phone}

*ITENS DO PEDIDO:*
"""
        for item in db_order.items:
            product = ProductService.get_product(db, item.product_id)
            summary += f"\n• {product.name if product else 'Produto'} - Qtd: {item.quantity} - R$ {item.subtotal:.2f}"

        summary += f"\n\n💰 *TOTAL:* R$ {db_order.total_amount:.2f}"
        summary += f"\n📍 *Endereço:* {db_order.delivery_address or 'Não informado'}"
        summary += f"\n📝 *Status:* {db_order.status}"

        if db_order.notes:
            summary += f"\n📌 *Observações:* {db_order.notes}"

        return {"text": summary, "order_id": db_order.id}

    @staticmethod
    def get_order_stats(db: Session) -> dict:
        """Retorna estatísticas dos pedidos"""
        total_orders = db.query(func.count(Order.id)).scalar()
        total_revenue = db.query(func.sum(Order.total_amount)).scalar() or 0.0
        pending_orders = db.query(func.count(Order.id)).filter(Order.status == "pending").scalar()

        return {
            "total_orders": total_orders,
            "total_revenue": total_revenue,
            "pending_orders": pending_orders,
        }
