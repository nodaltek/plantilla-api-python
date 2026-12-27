# Plantilla de API en Python

Punto de partida para proyectos nuevos: FastAPI, pruebas, Docker y despliegue automático.

## Crear un proyecto

Botón **Use this template**, o desde la terminal:

```bash
gh repo create nodaltek/mi-proyecto --private --clone --template nodaltek/plantilla-api-python
```

## Desarrollo

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload   # http://localhost:8000/docs
pytest && ruff check .
```

## Qué hace sola

| Evento | Acción |
| --- | --- |
| Pull request | Revisa estilo y corre las pruebas |
| Push a `main` | Además, publica la imagen en GitHub Container Registry |
| Etiqueta `v1.2.0` | Publica la imagen con esa versión |
| Cada mes | Dependabot propone actualizaciones |

## Activar el despliegue a un servidor

1. En el servidor, deja `compose.yaml` y un `.env` con `IMAGEN=ghcr.io/nodaltek/mi-proyecto:latest` en `/srv/app`.
2. Crea los secretos `SSH_HOST`, `SSH_USUARIO`, `SSH_LLAVE` y `SSH_KNOWN_HOSTS`.
3. Crea la variable `DESPLIEGUE` con valor `ssh`.

Usa una llave exclusiva para despliegue y un usuario sin acceso de administrador.
