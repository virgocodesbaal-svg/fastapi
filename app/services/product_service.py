from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse
from typing import List, Optional


class ProductService:
    @staticmethod
    def create_product(db: Session, product: ProductCreate) -> Product:
        """Cria um novo produto"""
        db_product = Product(**product.dict())
        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        return db_product

    @staticmethod
    def get_product(db: Session, product_id: int) -> Optional[Product]:
        """Busca um produto por ID"""
        return db.query(Product).filter(Product.id == product_id).first()

    @staticmethod
    def get_products(
        db: Session,
        skip: int = 0,
        limit: int = 100,
        category: Optional[str] = None,
        search: Optional[str] = None,
        only_active: bool = True,
    ) -> List[Product]:
        """Lista produtos com filtros opcionais"""
        query = db.query(Product)

        if only_active:
            query = query.filter(Product.is_active == True)

        if category:
            query = query.filter(Product.category == category)

        if search:
            query = query.filter(
                func.lower(Product.name).contains(search.lower())
                | func.lower(Product.description).contains(search.lower())
            )

        return query.offset(skip).limit(limit).all()

    @staticmethod
    def update_product(db: Session, product_id: int, product: ProductUpdate) -> Optional[Product]:
        """Atualiza um produto"""
        db_product = db.query(Product).filter(Product.id == product_id).first()
        if not db_product:
            return None

        update_data = product.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_product, field, value)

        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        return db_product

    @staticmethod
    def delete_product(db: Session, product_id: int) -> bool:
        """Deleta um produto"""
        db_product = db.query(Product).filter(Product.id == product_id).first()
        if not db_product:
            return False

        db.delete(db_product)
        db.commit()
        return True

    @staticmethod
    def check_stock(db: Session, product_id: int, quantity: int) -> bool:
        """Verifica se há estoque suficiente"""
        product = db.query(Product).filter(Product.id == product_id).first()
        return product is not None and product.stock >= quantity

    @staticmethod
    def reduce_stock(db: Session, product_id: int, quantity: int) -> bool:
        """Reduz o estoque de um produto"""
        product = db.query(Product).filter(Product.id == product_id).first()
        if not product or product.stock < quantity:
            return False

        product.stock -= quantity
        db.add(product)
        db.commit()
        return True

    @staticmethod
    def get_categories(db: Session) -> List[str]:
        """Retorna todas as categorias"""
        categories = db.query(Product.category).distinct().all()
        return [cat[0] for cat in categories if cat[0]]
