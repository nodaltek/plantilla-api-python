from fastapi import FastAPI

app = FastAPI(title="API")


@app.get("/salud")
def salud() -> dict[str, str]:
    """Lo consultan Docker y el monitoreo para saber si la API responde."""
    return {"estado": "ok"}
