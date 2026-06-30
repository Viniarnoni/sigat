from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.ativo import AtivoCreate, AtivoResponse
from app.services.ativo_service import ativo_service
from app.schemas.ativo import AtivoUpdate
from fastapi import HTTPException, status

router = APIRouter()

@router.post("/", response_model=AtivoResponse)
def cadastrar_ativo(ativo_in: AtivoCreate, db: Session = Depends(get_db)):
    return ativo_service.cadastrar_ativo(db, ativo_in=ativo_in)

@router.get("/", response_model=List[AtivoResponse])
def listar_ativos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return ativo_service.listar_ativos(db, skip=skip, limit=limit)

@router.put("/{ativo_id}", response_model=AtivoResponse)
def atualizar_ativo(ativo_id: int, dados: AtivoUpdate, db: Session = Depends(get_db)):
    ativo_atualizado = ativo_service.atualizar_ativo(db, ativo_id=ativo_id, dados=dados)
    if not ativo_atualizado:
        raise HTTPException(status_code=404, detail="Ativo não localizado para atualização.")
    return ativo_atualizado

@router.delete("/{ativo_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_ativo(ativo_id: int, db: Session = Depends(get_db)):
    sucesso = ativo_service.deletar_ativo(db, ativo_id=ativo_id)
    if not sucesso:
        raise HTTPException(status_code=404, detail="Ativo não localizado.")
    return None
from app.schemas.ativo import AtivoUpdate
from fastapi import HTTPException, status

@router.put("/{ativo_id}", response_model=AtivoResponse)
def atualizar_ativo(ativo_id: int, dados: AtivoUpdate, db: Session = Depends(get_db)):
    ativo_atualizado = ativo_service.atualizar_ativo(db, ativo_id=ativo_id, dados=dados)
    if not ativo_atualizado:
        raise HTTPException(status_code=404, detail="Ativo não localizado para atualização.")
    return ativo_atualizado

@router.delete("/{ativo_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_ativo(ativo_id: int, db: Session = Depends(get_db)):
    sucesso = ativo_service.deletar_ativo(db, ativo_id=ativo_id)
    if not sucesso:
        raise HTTPException(status_code=404, detail="Ativo não localizado.")
    return None
