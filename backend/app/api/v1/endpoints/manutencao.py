from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.ordem_servico import (
    OrdemServicoCreate,
    OrdemServicoResponse,
    OrdemServicoStatusUpdate,
    OrdemServicoUpdate,
)
from app.services.manutencao_service import manutencao_service

router = APIRouter()


@router.post("/", response_model=OrdemServicoResponse)
def abrir_ordem_servico(dados: OrdemServicoCreate, db: Session = Depends(get_db)):
    return manutencao_service.criar(db, dados)


@router.get("/", response_model=List[OrdemServicoResponse])
def listar_ordens_servico(
    q: Optional[str] = None,
    status: Optional[str] = None,
    ativo_id: Optional[int] = None,
    prioridade: Optional[str] = None,
    skip: int = 0,
    limit: int = 500,
    db: Session = Depends(get_db),
):
    return manutencao_service.listar(
        db, q=q, status=status, ativo_id=ativo_id, prioridade=prioridade, skip=skip, limit=limit
    )


@router.get("/{os_id}", response_model=OrdemServicoResponse)
def obter_ordem_servico(os_id: int, db: Session = Depends(get_db)):
    return manutencao_service.obter(db, os_id)


@router.put("/{os_id}", response_model=OrdemServicoResponse)
def atualizar_ordem_servico(
    os_id: int, dados: OrdemServicoUpdate, db: Session = Depends(get_db)
):
    return manutencao_service.atualizar(db, os_id, dados)


@router.patch("/{os_id}/status", response_model=OrdemServicoResponse)
def atualizar_status_ordem(
    os_id: int, dados: OrdemServicoStatusUpdate, db: Session = Depends(get_db)
):
    return manutencao_service.atualizar_status(db, os_id, dados)


@router.delete("/{os_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_ordem_servico(os_id: int, db: Session = Depends(get_db)):
    if not manutencao_service.deletar(db, os_id):
        raise HTTPException(status_code=404, detail="Ordem de serviço não localizada.")
    return None
