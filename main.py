# Punto de entrada para publicar la app (por ejemplo, en Railway).
# Railway detecta FastAPI y arranca solo con: uvicorn main:app
# Este archivo solo trae la app real, que está en app/main.py.
from app.main import app  # noqa: F401
