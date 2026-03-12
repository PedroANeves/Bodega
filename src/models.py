from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from src.database import engine


class Base(DeclarativeBase): ...


# create tables
Base.metadata.create_all(bind=engine)


class Item(Base):
    __tablename__ = "items"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(index=True)
    price: Mapped[float]
    quantity: Mapped[int]
