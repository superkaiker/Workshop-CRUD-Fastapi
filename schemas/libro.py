
from pydantic import BaseModel, ConfigDict, Field

from schemas.genero import GeneroResponse


class LibroBase(BaseModel):
    titulo: str
    autor: str


class LibroCreate(LibroBase):
    genero_ids: list[int] = Field(default_factory=list)


class LibroUpdate(LibroBase):
    genero_ids: list[int] = Field(default_factory=list)


class LibroResponse(LibroBase):
    id: int
    generos: list[GeneroResponse] = Field(default_factory=list)

    model_config = ConfigDict(from_attributes=True)
