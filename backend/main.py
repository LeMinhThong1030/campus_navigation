from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from backend import db, routing, users

db.init_db()

app = FastAPI(title="VGU Campus Navigation")

app.include_router(users.router, prefix="/api")
app.include_router(routing.router, prefix="/api")

app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
