from datetime import datetime, timezone
from decimal import Decimal

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from .models import Product, ProductVariant


def seed_database(session: Session) -> None:
    if session.scalar(select(func.count()).select_from(Product)):
        return

    now = datetime.now(timezone.utc)
    products = [
        Product(
            name="Essential Cotton T-Shirt",
            category="T-shirt",
            description="Soft pre-shrunk cotton T-shirt ready for your custom design.",
            base_price=Decimal("24.99"),
            image_url="https://images.unsplash.com/photo-1581655353564-df123a1eb820?w=1200&auto=format&fit=crop",
            created_at=now,
            updated_at=now,
            variants=[
                ProductVariant(size="S", color="White", price=Decimal("24.99"), stock=15),
                ProductVariant(size="M", color="White", price=Decimal("24.99"), stock=8),
                ProductVariant(size="L", color="White", price=Decimal("24.99"), stock=0),
                ProductVariant(size="XL", color="Black", price=Decimal("26.99"), stock=3),
            ],
        ),
        Product(
            name="Ceramic Art Mug",
            category="Mug",
            description="Durable ceramic mug with a full-wrap printable area and glossy finish.",
            base_price=Decimal("16.99"),
            image_url="https://images.unsplash.com/photo-1514228742587-6b1558fcca3d?w=1200&auto=format&fit=crop",
            created_at=now,
            updated_at=now,
            variants=[
                ProductVariant(size="11 oz", color="White", price=Decimal("16.99"), stock=20),
                ProductVariant(size="15 oz", color="White", price=Decimal("19.99"), stock=10),
                ProductVariant(size="11 oz", color="Black", price=Decimal("17.99"), stock=0),
            ],
        ),
        Product(
            name="Gallery Canvas Print",
            category="Canvas",
            description="Premium personalized wall art stretched over solid pine wood bars.",
            base_price=Decimal("39.99"),
            image_url="https://images.unsplash.com/photo-1541961017774-22349e4a1262?w=1200&auto=format&fit=crop",
            created_at=now,
            updated_at=now,
            variants=[
                ProductVariant(size='8×10 in', color="Standard", price=Decimal("39.99"), stock=25),
                ProductVariant(size='12×16 in', color="Standard", price=Decimal("54.99"), stock=18),
                ProductVariant(size='24×30 in', color="Standard", price=Decimal("99.99"), stock=0),
            ],
        ),
    ]
    session.add_all(products)
    session.commit()

