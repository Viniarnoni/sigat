from typing import Optional

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.estoque_repository import estoque_repository
from app.repositories.historico_repository import HistoricoRepository
from app.schemas.estoque import EstoqueCreate
from app.schemas.historico import HistoricoMovimentacaoCreate
from app.utils.export import gerar_csv


class EstoqueService:
    def cadastrar_item(self, db: Session, item_in: EstoqueCreate):
        item_existente = estoque_repository.get_by_item(db, item=item_in.item)
        if item_existente:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Este item já está cadastrado no estoque. Atualize a quantidade.",
            )
        return estoque_repository.create(db, obj_in=item_in)

    def atualizar_quantidade(
        self,
        db: Session,
        item_id: int,
        nova_qtd: int,
        justificativa: str = "Ajuste manual",
        estoque_minimo: Optional[int] = None,
    ):
        db_item = estoque_repository.get(db, id=item_id)
        if not db_item:
            raise HTTPException(status_code=404, detail="Item não encontrado no estoque.")
        if nova_qtd < 0:
            raise HTTPException(status_code=400, detail="A quantidade não pode ser negativa.")
        if estoque_minimo is not None and estoque_minimo < 0:
            raise HTTPException(status_code=400, detail="Estoque mínimo não pode ser negativo.")

        qtd_antiga = db_item.quantidade
        diferenca = nova_qtd - qtd_antiga

        if diferenca != 0:
            tipo_movimentacao = "ENTRADA" if diferenca > 0 else "SAIDA"
            schema_historico = HistoricoMovimentacaoCreate(
                item_id=item_id,
                tipo=tipo_movimentacao,
                quantidade_alterada=abs(diferenca),
                justificativa=justificativa,
            )
            HistoricoRepository.criar_registro(db, schema=schema_historico)

        db_item.quantidade = nova_qtd
        if estoque_minimo is not None:
            db_item.estoque_minimo = estoque_minimo
        db.commit()
        db.refresh(db_item)
        return db_item

    def deletar_item(self, db: Session, item_id: int) -> bool:
        db_item = estoque_repository.get(db, id=item_id)
        if not db_item:
            return False

        db.delete(db_item)
        db.commit()
        return True

    def listar_estoque(
        self,
        db: Session,
        *,
        q: Optional[str] = None,
        alerta_reposicao: Optional[bool] = None,
        skip: int = 0,
        limit: int = 500,
    ):
        return estoque_repository.buscar(
            db, q=q, alerta_reposicao=alerta_reposicao, skip=skip, limit=limit
        )

    def exportar_csv(
        self,
        db: Session,
        *,
        q: Optional[str] = None,
        alerta_reposicao: Optional[bool] = None,
    ):
        itens = self.listar_estoque(
            db, q=q, alerta_reposicao=alerta_reposicao, limit=5000
        )
        linhas = [
            {
                "item": i.item,
                "quantidade": i.quantidade,
                "estoque_minimo": i.estoque_minimo,
                "alerta_reposicao": "Sim" if i.alerta_reposicao else "Nao",
                "descricao": i.descricao or "",
            }
            for i in itens
        ]
        return gerar_csv(linhas, "sigat-estoque.csv")


estoque_service = EstoqueService()
