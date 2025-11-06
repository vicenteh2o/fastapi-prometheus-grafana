from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello Metrics!"}

Instrumentator().instrument(app).expose(app)