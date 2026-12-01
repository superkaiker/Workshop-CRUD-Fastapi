
from pydantic import BaseModel, ConfigDict


class GeneroBase(BaseModel):
    nombre: str


class GeneroCreate(GeneroBase):
    pass


class GeneroUpdate(GeneroBase):
    pass


class GeneroResponse(GeneroBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
