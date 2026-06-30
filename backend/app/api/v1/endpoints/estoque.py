# ============================================================
# SIGAT - Sistema Integrado de Gestão de Ativos de TI
# Arquivo: app/api/v1/endpoints/estoque.py
# Propósito: Roteador e Endpoints para gerenciamento do Estoque
# ============================================================

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.estoque import EstoqueCreate, EstoqueUpdate, EstoqueResponse
from app.schemas.historico import HistoricoMovimentacaoResponse # Importando o schema novo
from app.services.estoque_service import estoque_service
from app.repositories.historico_repository import HistoricoRepository # Importando o repositório novo

router = APIRouter()

# Rota POST: Cadastra um novo insumo/consumível no inventário
@router.post("/", response_model=EstoqueResponse)
def cadastrar_item(item_in: EstoqueCreate, db: Session = Depends(get_db)):
    return estoque_service.cadastrar_item(db, item_in=item_in)

# Rota GET: Lista todos os itens e calcula os alertas de reposição
@router.get("/", response_model=List[EstoqueResponse])
def listar_estoque(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return estoque_service.listar_estoque(db, skip=skip, limit=limit)

# Rota PATCH: Atualiza pontualmente a quantidade em estoque de um item e gera histórico
@router.patch("/{item_id}/quantidade", response_model=EstoqueResponse)
def atualizar_quantidade(item_id: int, dados: EstoqueUpdate, db: Session = Depends(get_db)):
    # Passamos a justificativa padrão se o front não enviar uma detalhada
    justificativa = getattr(dados, "justificativa", "Ajuste manual de saldo via painel")
    return estoque_service.atualizar_quantidade(db, item_id=item_id, nova_qtd=dados.quantidade, justificativa=justificativa)

# Rota DELETE: Remove um item do estoque do almoxarifado
@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_item(item_id: int, db: Session = Depends(get_db)):
    sucesso = estoque_service.deletar_item(db, item_id=item_id)
    if not sucesso:
        raise HTTPException(status_code=404, detail="Item não localizado no almoxarifado.")
    return None

# Rota GET Histórico: Retorna todas as movimentações gerais do sistema para auditoria
@router.get("/historico/geral", response_model=List[HistoricoMovimentacaoResponse])
def listar_historico_geral(db: Session = Depends(get_db)):
    return HistoricoRepository.listar_tudo(db)