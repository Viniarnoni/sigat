from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.usuario import UsuarioCreate, UsuarioResponse
from app.services.usuario_service import usuario_service

router = APIRouter()

@router.post("/", response_model=UsuarioResponse)
def cadastrar_usuario(usuario_in: UsuarioCreate, db: Session = Depends(get_db)):
    return usuario_service.cadastrar_usuario(db, usuario_in=usuario_in)

@router.get("/", response_model=List[UsuarioResponse])
def listar_usuarios(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return usuario_service.listar_usuarios(db, skip=skip, limit=limit)
