from fastapi import FastAPI

from .database import engine, Base
from .routers import auth as auth_router, users as users_router

app = FastAPI(title="fastapi-auth-lab")


# Cria as tabelas no banco (SQLite) ao iniciar a aplicação.
Base.metadata.create_all(bind=engine)


app.include_router(auth_router.router, prefix="/auth", tags=["auth"])
app.include_router(users_router.router, prefix="/users", tags=["users"])
