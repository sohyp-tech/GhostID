from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import users
from fastapi.staticfiles import StaticFiles
from app.core.database.database import engine, Base

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_headers=["*"],
    allow_methods=["*"]
)

app.include_router(users.router)

app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

Base.metadata.create_all( bind = engine )

@app.get("/")
def home():
    return {
        "page": "home page"
    }