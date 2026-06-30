from pydantic import BaseModel, EmailStr
from app.models.usuario import UserRole

# Atributos comuns compartilhados
class UsuarioBase(BaseModel):
    nome: str
    email: EmailStr
    setor: str
    role: UserRole = UserRole.LEITURA

# Dados recebidos na criação (Contém a senha pura)
class UsuarioCreate(UsuarioBase):
    senha: str

# Dados retornados pela API (Nunca expõe a senha)
class UsuarioResponse(UsuarioBase):
    id: int

    class Config:
        from_attributes = True
