
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database.database import get_db
from schemas.genero import GeneroCreate, GeneroUpdate, GeneroResponse
from schemas.libro import LibroResponse
from controllers.genero_controller import (
    crear_genero,
    obtener_generos,
    obtener_genero,
    actualizar_genero,
    eliminar_genero
)


router = APIRouter(
    prefix="/generos",
    tags=["Géneros"]
)


@router.post("/", response_model=GeneroResponse, status_code=status.HTTP_201_CREATED)
def crear(genero: GeneroCreate, db: Session = Depends(get_db)):
    return crear_genero(db, genero)


@router.get("/", response_model=list[GeneroResponse])
def listar(db: Session = Depends(get_db)):
    return obtener_generos(db)


@router.get("/{genero_id}", response_model=GeneroResponse)
def consultar(genero_id: int, db: Session = Depends(get_db)):
    genero = obtener_genero(db, genero_id)

    if genero is None:
        raise HTTPException(status_code=404, detail="Género no encontrado")

    return genero


# NUEVO: consultar los libros de un género
@router.get("/{genero_id}/libros", response_model=list[LibroResponse])
def obtener_libros_de_genero(genero_id: int, db: Session = Depends(get_db)):
    genero = obtener_genero(db, genero_id)

    if genero is None:
        raise HTTPException(status_code=404, detail="Género no encontrado")

    return genero.libros


@router.put("/{genero_id}", response_model=GeneroResponse)
def actualizar(genero_id: int, datos: GeneroUpdate, db: Session = Depends(get_db)):
    genero = actualizar_genero(db, genero_id, datos)

    if genero is None:
        raise HTTPException(status_code=404, detail="Género no encontrado")

    return genero


@router.delete("/{genero_id}", response_model=GeneroResponse)
def eliminar(genero_id: int, db: Session = Depends(get_db)):
    genero = eliminar_genero(db, genero_id)

    if genero is None:
        raise HTTPException(status_code=404, detail="Género no encontrado")

    return genero
