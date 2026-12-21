import logging
from logging.handlers import RotatingFileHandler

import psycopg
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from routers.products import router

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

file_handler = RotatingFileHandler(
    filename="app.log",
    maxBytes=1_000_000,
    backupCount=3, 
    encoding="utf-8"
)
handler = logging.StreamHandler()

formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

file_handler.setFormatter(formatter)
handler.setFormatter(formatter)
logger.addHandler(file_handler)
logger.addHandler(handler)

app = FastAPI() 
app.include_router(router)


@app.exception_handler(psycopg.OperationalError)
def database_error_handler(request: Request, exc: psycopg.OperationalError):
    logger.error(f"Database error: {exc}", exc_info=(type(exc), exc, exc.__traceback__))
    return JSONResponse(
        status_code=503,
        content={"detail": "Database temporarily unavailable"}
    )


@app.get("/")
def home():
    return {"message": "My first FastAPI server"}