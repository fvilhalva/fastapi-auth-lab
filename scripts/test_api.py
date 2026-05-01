from fastapi.testclient import TestClient

from app.main import app
from app.database import SessionLocal
from app import models


client = TestClient(app)


def create_user(username, email, password):
    res = client.post(
        "/auth/register",
        json={"username": username, "email": email, "password": password},
    )
    return res


def login(username, password):
    res = client.post("/auth/login", json={"username": username, "password": password})
    return res


def promote_to_admin(username):
    db = SessionLocal()
    try:
        user = db.query(models.User).filter(models.User.username == username).first()
        if user:
            user.role = "admin"
            db.add(user)
            db.commit()
    finally:
        db.close()


if __name__ == "__main__":
    print("Criando usuário 'alice'...")
    r = create_user("alice", "alice@example.com", "secret")
    print(r.status_code, r.json())

    print("Fazendo login como 'alice'...")
    r = login("alice", "secret")
    print(r.status_code, r.json())
    token = None
    if r.status_code == 200:
        token = r.json().get("access_token")

    if token:
        print("Acessando /users/me com token de alice...")
        r = client.get("/users/me", headers={"Authorization": f"Bearer {token}"})
        print(r.status_code, r.json())

    # Criar e promover admin
    print("Criando usuário 'admin' e promovendo para admin...")
    r = create_user("admin", "admin@example.com", "adminpass")
    print(r.status_code, r.json())
    promote_to_admin("admin")

    print("Fazendo login como 'admin'...")
    r = login("admin", "adminpass")
    print(r.status_code, r.json())
    admin_token = None
    if r.status_code == 200:
        admin_token = r.json().get("access_token")

    if admin_token:
        print("Acessando /users/admin com token de admin...")
        r = client.get("/users/admin", headers={"Authorization": f"Bearer {admin_token}"})
        print(r.status_code, r.json())

    print("Teste finalizado.")
