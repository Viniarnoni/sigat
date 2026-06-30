# ============================================================
# SIGAT - Sistema Integrado de GestÃ£o de Ativos de TI
# Arquivo: app/services/estoque_service.py
# PropÃ³sito: Regras de negÃ³cio e validaÃ§Ãµes do MÃ³dulo de Estoque
# ============================================================

from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.repositories.estoque_repository import estoque_repository
from app.repositories.historico_repository import HistoricoRepository
from app.schemas.estoque import EstoqueCreate
from app.schemas.historico import HistoricoMovimentacaoCreate

class EstoqueService:
    # Valida se o item jÃ¡ existe antes de efetuar a gravaÃ§Ã£o
    def cadastrar_item(self, db: Session, item_in: EstoqueCreate):
        item_existente = estoque_repository.get_by_item(db, item=item_in.item)
        if item_existente:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Este item jÃ¡ estÃ¡ cadastrado no estoque. Atualize a quantidade."
            )
        return estoque_repository.create(db, obj_in=item_in)

    # Aplica validaÃ§Ã£o de quantidade, gera auditoria e salva o histÃ³rico
    def atualizar_quantidade(self, db: Session, item_id: int, nova_qtd: int, justificativa: str = "Ajuste manual"):
        db_item = estoque_repository.get(db, id=item_id)
        if not db_item:
            raise HTTPException(status_code=404, detail="Item nÃ£o encontrado no estoque.")
        if nova_qtd < 0:
            raise HTTPException(status_code=400, detail="A quantidade nÃ£o pode ser negativa.")
        
        # --- LÃ³gica do HistÃ³rico de MovimentaÃ§Ãµes (OpÃ§Ã£o 2) ---
        qtd_antiga = db_item.quantidade
        diferenca = nova_qtd - qtd_antiga

        if diferenca != 0:
            tipo_movimentacao = "ENTRADA" if diferenca > 0 else "SAIDA"
            
            # Cria o schema para inserÃ§Ã£o no repositÃ³rio de histÃ³rico
            schema_historico = HistoricoMovimentacaoCreate(
                item_id=item_id,
                tipo=tipo_movimentacao,
                quantidade_alterada=abs(diferenca), # Guardamos sempre o valor absoluto (positivo)
                justificativa=justificativa
            )
            # Salva na tabela de histÃ³rico
            HistoricoRepository.criar_registro(db, schema=schema_historico)
        # ------------------------------------------------------

        db_item.quantidade = nova_qtd
        db.commit()
        db.refresh(db_item)
        return db_item

    # Remove o item do estoque (OpÃ§Ã£o 1)
    def deletar_item(self, db: Session, item_id: int) -> bool:
        db_item = estoque_repository.get(db, id=item_id)
        if not db_item:
            return False
        
        db.delete(db_item)
        db.commit()
        return True

    # Retorna a listagem geral com paginaÃ§Ã£o padrÃ£o
    def listar_estoque(self, db: Session, skip: int = 0, limit: int = 100):
        return estoque_repository.get_multi(db, skip=skip, limit=limit)

estoque_service = EstoqueService()
