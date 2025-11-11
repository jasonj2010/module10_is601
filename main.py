# main.py

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.templating import Jinja2Templates
from app.db import Base, engine
from app.routes_user import router as users_router

app = FastAPI(title="FastAPI Calculator + Users")
templates = Jinja2Templates(directory="templates")

# Create tables on startup (simple alternative to Alembic for this module)
@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

@app.get("/")
def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(users_router)

# Optional: global error handler (simple)
@app.exception_handler(Exception)
async def all_errors(request: Request, exc: Exception):
    return JSONResponse(status_code=500, content={"error": str(exc)})
