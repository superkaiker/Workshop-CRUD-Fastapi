
from sqlalchemy.orm import Session

from models.libro import Libro
from models.genero import Genero
from schemas.libro import LibroCreate, LibroUpdate


# CREATE: crear un libro
def crear_libro(db: Session, libro: LibroCreate):
    nuevo_libro = Libro(
        titulo=libro.titulo,
        autor=libro.autor
    )

    # Asociar los géneros seleccionados
    if libro.genero_ids:
        generos = db.query(Genero).filter(
            Genero.id.in_(libro.genero_ids)
        ).all()

        nuevo_libro.generos = generos

    db.add(nuevo_libro)
    db.commit()
    db.refresh(nuevo_libro)

    return nuevo_libro


# READ: consultar todos los libros
def obtener_libros(db: Session):
    return db.query(Libro).all()


# READ: consultar un libro por su ID
def obtener_libro(db: Session, libro_id: int):
    return db.query(Libro).filter(
        Libro.id == libro_id
    ).first()


# UPDATE: actualizar un libro
def actualizar_libro(
    db: Session,
    libro_id: int,
    datos: LibroUpdate
):
    libro = obtener_libro(db, libro_id)

    if libro is None:
        return None

    libro.titulo = datos.titulo
    libro.autor = datos.autor

    generos = db.query(Genero).filter(
        Genero.id.in_(datos.genero_ids)
    ).all()

    libro.generos = generos

    db.commit()
    db.refresh(libro)

    return libro


# DELETE: eliminar un libro
def eliminar_libro(db: Session, libro_id: int):
    libro = obtener_libro(db, libro_id)

    if libro is None:
        return None

    db.delete(libro)
    db.commit()

    return libro
