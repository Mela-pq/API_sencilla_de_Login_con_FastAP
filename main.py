from fastapi import FastAPI
from sqlmodel import SQLModel

app = FastAPI()

class User(SQLModel):
    id: int
    username: str
    password: str
    
Usuario = [User(id=1, username="MEL", password="1234")]

@app.get("/")
def read_root():
    return {"LOGIN": "MEL:)"}

@app.post("/login")
def login(username: str, password: str):
    for usuario in Usuario:
        if usuario.username == username and usuario.password == password:
            return {"message": "Correcto"}
    return {"message": "El usuario o la contrasela es incorrecta"}

@app.post("/register")
def register(username: str, password: str):
    for usuario in Usuario:
        if usuario.username == username and usuario.password == password:
            return {"message": "Sin registro el usuario o la contraseña ya existe"}
    new_id = len(Usuario) + 1
    new_user = User(id=new_id, username=username, password=password)
    Usuario.append(new_user)  
    return {"message": "Usuario registrado correctamente", "user_id": new_id}


@app.get("/users")
def obtener_usuarios():
    return Usuario    

    

    
