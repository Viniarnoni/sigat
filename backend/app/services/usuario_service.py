from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.repositories.usuario_repository import usuario_repository
from app.schemas.usuario import UsuarioCreate

class UsuarioService:
    def cadastrar_usuario(self, db: Session, usuario_in: UsuarioCreate):
        # Verifica se o email já está cadastrado
        usuario_existente = usuario_repository.get_by_email(db, email=usuario_in.email)
        if usuario_existente:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="O e-mail informado já está cadastrado no sistema."
            )
        return usuario_repository.create(db, obj_in=usuario_in)

    def listar_usuarios(self, db: Session, skip: int = 0, limit: int = 100):
        return usuario_repository.get_multi(db, skip=skip, limit=limit)

usuario_service = UsuarioService()
