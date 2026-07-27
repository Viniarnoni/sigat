from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.ativo import AtivoCreate, AtivoResponse, AtivoUpdate, HistoricoAtivoResponse
from app.services.ativo_service import ativo_service

router = APIRouter()


@router.get("/export")
def exportar_ativos_csv(
    q: Optional[str] = None,
    tipo: Optional[str] = None,
    status: Optional[str] = None,
    setor: Optional[str] = None,
    db: Session = Depends(get_db),
):
    return ativo_service.exportar_csv(db, q=q, tipo=tipo, status=status, setor=setor)


@router.post("/", response_model=AtivoResponse)
def cadastrar_ativo(ativo_in: AtivoCreate, db: Session = Depends(get_db)):
    return ativo_service.cadastrar_ativo(db, ativo_in=ativo_in)


@router.get("/", response_model=List[AtivoResponse])
def listar_ativos(
    q: Optional[str] = None,
    tipo: Optional[str] = None,
    status: Optional[str] = None,
    setor: Optional[str] = None,
    skip: int = 0,
    limit: int = 500,
    db: Session = Depends(get_db),
):
    return ativo_service.listar_ativos(
        db, q=q, tipo=tipo, status=status, setor=setor, skip=skip, limit=limit
    )


@router.get("/{ativo_id}/historico", response_model=List[HistoricoAtivoResponse])
def listar_historico_ativo(ativo_id: int, db: Session = Depends(get_db)):
    return ativo_service.listar_historico(db, ativo_id=ativo_id)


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
