# fastapi-auth-lab

Projeto educativo para estudar autenticação com FastAPI, JWT, hashing de senhas e rotas protegidas.

Pré-requisitos
- Python 3.11+

Instalação

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Rodando a API

```bash
uvicorn app.main:app --reload
```

Testando com a documentação interativa
- Abra `http://127.0.0.1:8000/docs`

O que é JWT
- JWT (JSON Web Token) é um padrão para representar claims de forma segura entre duas partes. Aqui usamos um token assinado (HS256) que inclui o id do usuário no claim `sub` e a `role` para fins educativos.

Por que hashear senhas
- Senhas NUNCA devem ser armazenadas em texto puro. Usamos `bcrypt` via `passlib` para gerar um `hashed_password` irreversível.

Como funcionam as rotas protegidas
- O cliente envia `Authorization: Bearer <token>`.
- A dependência lê o token, decodifica o JWT, extrai `sub` e busca o usuário no banco.
- Se válido e usuário ativo, a rota prossegue.

Autenticação vs Autorização
- Autenticação: verificar identidade (login).
- Autorização: verificar permissões (por exemplo, `role == "admin"`).

Melhorias antes de produção
- Usar segredo forte vindo de `SECRET_KEY` em variáveis de ambiente.
- Implementar refresh tokens.
- Adicionar auditoria, rate limiting, proteção contra brute force.
- Usar banco de dados real e migrações (Alembic).

Exemplos de curl

- Registrar um usuário:

```bash
curl -X POST "http://127.0.0.1:8000/auth/register" -H "Content-Type: application/json" -d '{"username":"alice","email":"alice@example.com","password":"secret"}'
```

- Fazer login e obter token:

```bash
curl -X POST "http://127.0.0.1:8000/auth/login" -H "Content-Type: application/json" -d '{"username":"alice","password":"secret"}'
```

- Acessar `/users/me` com token:

```bash
curl -H "Authorization: Bearer <TOKEN>" http://127.0.0.1:8000/users/me
```

- Acessar `/users/admin` com token (precisa ser `role: admin`):

```bash
curl -H "Authorization: Bearer <TOKEN>" http://127.0.0.1:8000/users/admin
```

Observações finais
O projeto foi mantido propositalmente simples e educacional. Os comentários no código explicam o fluxo de autenticação.
# fastapi-auth-lab
Authentication lab with FastAPI, JWT, password hashing, protected routes, and role-based access control.
