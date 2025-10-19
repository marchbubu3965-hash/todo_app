from fastapi import FastAPI
from app.routers import contacts, tasks, todos
from app.routers import health
from sqlalchemy import text
from app.core.database import engine


app = FastAPI()


@app.get("/healthz")
def healthz():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return {"ok": True, "db": "up"}
    except Exception as e:
        return {"ok": False, "db": "down", "error": str(e)}


app.include_router(contacts.router)
app.include_router(tasks.router)
app.include_router(todos.router)
app.include_router(health.router)


