from fastapi import FastAPI
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
import os

app = FastAPI()

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://user:pass@db:5432/usersdb"
)

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# перевірка


@app.get("/")
def home():
    return {"message": "User API is working"}

# отримати всіх користувачів


@app.get("/users")
def get_users():
    with SessionLocal() as session:
        users = session.execute(text("SELECT * FROM users")).mappings().all()
    return {"users": [dict(u) for u in users]}

# додати користувача


@app.post("/users")
def add_user(name: str):
    with SessionLocal() as session:
        session.execute(
            text("INSERT INTO users (name) VALUES (:name)"),
            {"name": name}
        )
        session.commit()
    return {"message": "User added"}
