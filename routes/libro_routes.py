
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database.database import get_db
from schemas.libro import LibroCreate, LibroUpdate, LibroResponse
from controllers.libro_controller import (
    crear_libro,
    obtener_libros,
    obtener_libro,
    actualizar_libro,
    eliminar_libro
)


router = APIRouter(
    prefix="/libros",
    tags=["Libros"]
)


@router.post(
    "/",
    response_model=LibroResponse,
    status_code=status.HTTP_201_CREATED
)
def crear(
    libro: LibroCreate,
    db: Session = Depends(get_db)
):
    return crear_libro(db, libro)


@router.get(
    "/",
    response_model=list[LibroResponse]
)
def listar(db: Session = Depends(get_db)):
    return obtener_libros(db)


@router.get(
    "/{libro_id}",
    response_model=LibroResponse
)
def consultar(
    libro_id: int,
    db: Session = Depends(get_db)
):
    libro = obtener_libro(db, libro_id)

    if libro is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Libro no encontrado"
        )

    return libro


@router.put(
    "/{libro_id}",
    response_model=LibroResponse
)
def actualizar(
    libro_id: int,
    datos: LibroUpdate,
    db: Session = Depends(get_db)
):
    libro = actualizar_libro(db, libro_id, datos)

    if libro is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Libro no encontrado"
        )

    return libro


@router.delete(
    "/{libro_id}",
    response_model=LibroResponse
)
def eliminar(
    libro_id: int,
    db: Session = Depends(get_db)
):
    libro = eliminar_libro(db, libro_id)

    if libro is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Libro no encontrado"
        )

    return libro
