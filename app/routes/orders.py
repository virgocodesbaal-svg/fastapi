from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.order import OrderCreate, OrderUpdate, OrderResponse
from app.services.order_service import OrderService
from app.utils.whatsapp import WhatsAppService
from typing import List, Optional

router = APIRouter(prefix="/api/orders", tags=["Orders"])


@router.post("/", response_model=OrderResponse)
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    """Cria um novo pedido"""
    db_order = OrderService.create_order(db, order)
    if not db_order:
        raise HTTPException(status_code=400, detail="Erro ao criar pedido. Verifique o estoque.")
    return db_order


@router.get("/{order_id}", response_model=OrderResponse)
def get_order(order_id: int, db: Session = Depends(get_db)):
    """Busca um pedido por ID"""
    order = OrderService.get_order(db, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Pedido não encontrado")
    return order


@router.get("/", response_model=List[OrderResponse])
def list_orders(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    status: Optional[str] = Query(None),
    customer_phone: Optional[str] = Query(None),
    db: Session = Depends(get_db),
):
    """Lista pedidos com filtros opcionais"""
    orders = OrderService.get_orders(
        db, skip=skip, limit=limit, status=status, customer_phone=customer_phone
    )
    return orders


@router.put("/{order_id}", response_model=OrderResponse)
def update_order(
    order_id: int, order_update: OrderUpdate, db: Session = Depends(get_db)
):
    """Atualiza um pedido"""
    updated_order = OrderService.update_order(db, order_id, order_update)
    if not updated_order:
        raise HTTPException(status_code=404, detail="Pedido não encontrado")
    return updated_order


@router.post("/{order_id}/cancel")
def cancel_order(order_id: int, db: Session = Depends(get_db)):
    """Cancela um pedido"""
    success = OrderService.cancel_order(db, order_id)
    if not success:
        raise HTTPException(status_code=400, detail="Não foi possível cancelar o pedido")
    return {"message": "Pedido cancelado com sucesso"}


@router.get("/{order_id}/whatsapp")
def get_order_whatsapp(order_id: int, db: Session = Depends(get_db)):
    """Retorna o link de WhatsApp para o pedido"""
    order = OrderService.get_order(db, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Pedido não encontrado")

    summary = OrderService.get_order_summary(db, order_id)
    whatsapp_link = WhatsAppService.generate_whatsapp_link(
        order.customer_phone, summary["text"]
    )

    return {
        "order_id": order_id,
        "customer_phone": order.customer_phone,
        "whatsapp_link": whatsapp_link,
        "message": summary["text"],
    }


@router.post("/{order_id}/send-whatsapp")
def send_order_whatsapp(order_id: int, db: Session = Depends(get_db)):
    """Envia o resumo do pedido via WhatsApp (simula envio)"""
    order = OrderService.get_order(db, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Pedido não encontrado")

    summary = OrderService.get_order_summary(db, order_id)
    notification = WhatsAppService.send_whatsapp_notification(
        order.customer_phone, summary["text"]
    )

    return {
        "order_id": order_id,
        "status": notification["status"],
        "message": notification["message"],
        "whatsapp_link": notification["link"],
    }


@router.get("/stats/summary")
def get_order_stats(db: Session = Depends(get_db)):
    """Retorna estatísticas dos pedidos"""
    stats = OrderService.get_order_stats(db)
    return stats
