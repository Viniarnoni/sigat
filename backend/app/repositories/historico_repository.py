from sqlalchemy.orm import Session
from app.models.historico import HistoricoMovimentacao
from app.schemas.historico import HistoricoMovimentacaoCreate

class HistoricoRepository:
    @staticmethod
    def criar_registro(db: Session, schema: HistoricoMovimentacaoCreate) -> HistoricoMovimentacao:
        db_historico = HistoricoMovimentacao(
            item_id=schema.item_id,
            tipo=schema.tipo,
            quantidade_alterada=schema.quantidade_alterada,
            justificativa=schema.justificativa
        )
        db.add(db_historico)
        db.commit()
        db.refresh(db_historico)
        return db_historico

    @staticmethod
    def listar_por_item(db: Session, item_id: int):
        return db.query(HistoricoMovimentacao).filter(HistoricoMovimentacao.item_id == item_id).all()

    @staticmethod
    def listar_tudo(db: Session):
        return db.query(HistoricoMovimentacao).order_by(HistoricoMovimentacao.data_movimentacao.desc()).all()