from fastapi import FastAPI

from routers.products import router

app = FastAPI()
app.include_router(router)


@app.get("/")
def home():
    return {"message": "My first FastAPI server"}