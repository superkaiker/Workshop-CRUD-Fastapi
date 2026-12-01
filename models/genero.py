from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.database import Base
from models.associations import libro_genero


class Genero(Base):
    __tablename__ = "generos"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    nombre: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False
    )

    libros = relationship(
        "Libro",
        secondary=libro_genero,
        back_populates="generos"
    )