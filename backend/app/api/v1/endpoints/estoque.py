from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.repositories.historico_repository import HistoricoRepository
from app.schemas.estoque import EstoqueCreate, EstoqueResponse, EstoqueUpdate
from app.schemas.historico import HistoricoMovimentacaoResponse
from app.services.estoque_service import estoque_service

router = APIRouter()


@router.get("/export")
def exportar_estoque_csv(
    q: Optional[str] = None,
    alerta_reposicao: Optional[bool] = None,
    db: Session = Depends(get_db),
):
    return estoque_service.exportar_csv(db, q=q, alerta_reposicao=alerta_reposicao)


@router.post("/", response_model=EstoqueResponse)
def cadastrar_item(item_in: EstoqueCreate, db: Session = Depends(get_db)):
    item = estoque_service.cadastrar_item(db, item_in=item_in)
    return EstoqueResponse(
        id=item.id,
        item=item.item,
        quantidade=item.quantidade,
        estoque_minimo=item.estoque_minimo,
        descricao=item.descricao,
        alerta_reposicao=item.alerta_reposicao,
    )


@router.get("/", response_model=List[EstoqueResponse])
def listar_estoque(
    q: Optional[str] = None,
    alerta_reposicao: Optional[bool] = None,
    skip: int = 0,
    limit: int = 500,
    db: Session = Depends(get_db),
):
    itens = estoque_service.listar_estoque(
        db, q=q, alerta_reposicao=alerta_reposicao, skip=skip, limit=limit
    )
    return [
        EstoqueResponse(
            id=i.id,
            item=i.item,
            quantidade=i.quantidade,
            estoque_minimo=i.estoque_minimo,
            descricao=i.descricao,
            alerta_reposicao=i.alerta_reposicao,
        )
        for i in itens
    ]


@router.patch("/{item_id}/quantidade", response_model=EstoqueResponse)
def atualizar_quantidade(item_id: int, dados: EstoqueUpdate, db: Session = Depends(get_db)):
    if dados.quantidade is None:
        raise HTTPException(status_code=400, detail="Quantidade é obrigatória.")
    justificativa = dados.justificativa or "Ajuste manual de saldo via painel"
    item = estoque_service.atualizar_quantidade(
        db,
        item_id=item_id,
        nova_qtd=dados.quantidade,
        justificativa=justificativa,
        estoque_minimo=dados.estoque_minimo,
    )
    return EstoqueResponse(
        id=item.id,
        item=item.item,
        quantidade=item.quantidade,
        estoque_minimo=item.estoque_minimo,
        descricao=item.descricao,
        alerta_reposicao=item.alerta_reposicao,
    )


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_item(item_id: int, db: Session = Depends(get_db)):
    sucesso = estoque_service.deletar_item(db, item_id=item_id)
    if not sucesso:
        raise HTTPException(status_code=404, detail="Item não localizado no almoxarifado.")
    return None


@router.get("/historico/geral", response_model=List[HistoricoMovimentacaoResponse])
def listar_historico_geral(db: Session = Depends(get_db)):
    return HistoricoRepository.listar_tudo(db)
