from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.database import Base
from models.associations import libro_genero


class Libro(Base):
    __tablename__ = "libros"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    titulo: Mapped[str] = mapped_column(
        String(200),
        nullable=False
    )

    autor: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    generos = relationship(
        "Genero",
        secondary=libro_genero,
        back_populates="libros"
    )