
from sqlalchemy.orm import Session

from models.genero import Genero
from schemas.genero import GeneroCreate, GeneroUpdate


# CREATE: crear un género
def crear_genero(db: Session, genero: GeneroCreate):
    nuevo_genero = Genero(
        nombre=genero.nombre
    )

    db.add(nuevo_genero)
    db.commit()
    db.refresh(nuevo_genero)

    return nuevo_genero


# READ: consultar todos los géneros
def obtener_generos(db: Session):
    return db.query(Genero).all()


# READ: consultar un género por su ID
def obtener_genero(db: Session, genero_id: int):
    return db.query(Genero).filter(
        Genero.id == genero_id
    ).first()


# UPDATE: actualizar un género
def actualizar_genero(
    db: Session,
    genero_id: int,
    datos: GeneroUpdate
):
    genero = obtener_genero(db, genero_id)

    if genero is None:
        return None

    genero.nombre = datos.nombre

    db.commit()
    db.refresh(genero)

    return genero


# DELETE: eliminar un género
def eliminar_genero(db: Session, genero_id: int):
    genero = obtener_genero(db, genero_id)

    if genero is None:
        return None

    db.delete(genero)
    db.commit()

    return genero
