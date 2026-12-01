from sqlalchemy import Column, ForeignKey, Integer, Table

from database.database import Base


libro_genero = Table(
    "libro_genero",
    Base.metadata,
    Column(
        "libro_id",
        Integer,
        ForeignKey("libros.id"),
        primary_key=True
    ),
    Column(
        "genero_id",
        Integer,
        ForeignKey("generos.id"),
        primary_key=True
    )
)
