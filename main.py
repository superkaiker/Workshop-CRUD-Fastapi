
from fastapi import FastAPI

from config.config_variables import settings
from routes.genero_routes import router as genero_router
from routes.libro_routes import router as libro_router


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)


# Registrar las rutas
app.include_router(genero_router)
app.include_router(libro_router)


@app.get("/", tags=["Inicio"])
def inicio():
    return {
        "mensaje": "Bienvenido a Workshop CRUD FastAPI",
        "version": settings.APP_VERSION
    }
