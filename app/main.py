from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from .config import get_settings
from .database import Base, build_engine, build_session_factory, get_session
from .models import Product
from .schemas import HealthResponse, ProductBase, ProductDetail
from .seed import seed_database


def create_app(database_url: str | None = None) -> FastAPI:
    settings = get_settings()
    engine = build_engine(database_url or settings.database_url)
    session_factory = build_session_factory(engine)

    @asynccontextmanager
    async def lifespan(_: FastAPI):
        Base.metadata.create_all(engine)
        with session_factory() as session:
            seed_database(session)
        yield
        engine.dispose()

    application = FastAPI(title="AI Commerce Products API", version="1.0.0", lifespan=lifespan)
    application.state.session_factory = session_factory
    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.allowed_origins,
        allow_credentials=True,
        allow_methods=["GET"],
        allow_headers=["*"],
    )

    @application.get("/")
    def root() -> dict[str, str]:
        return {"service": "AI Commerce Products API", "status": "ok"}

    @application.get("/health", response_model=HealthResponse)
    def health() -> HealthResponse:
        return HealthResponse(status="ok")

    @application.get("/products", response_model=list[ProductBase])
    def list_products(session: Session = Depends(get_session)) -> list[Product]:
        return list(session.scalars(select(Product).order_by(Product.id)).all())

    @application.get("/products/{product_id}", response_model=ProductDetail)
    def get_product(product_id: int, session: Session = Depends(get_session)) -> Product:
        product = session.scalar(
            select(Product).options(selectinload(Product.variants)).where(Product.id == product_id)
        )
        if product is None:
            raise HTTPException(status_code=404, detail="Product not found")
        return product

    return application


app = create_app()
