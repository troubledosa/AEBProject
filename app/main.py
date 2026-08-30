from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.api.routes import router


app = FastAPI(title="AEB AI Web Application")

app.mount(
    "/static",
    StaticFiles(directory="frontend"),
    name="static"
)

app.include_router(router)


@app.get("/")
def root():
    return FileResponse("frontend/index.html")