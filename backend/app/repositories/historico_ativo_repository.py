from datetime import datetime
from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.ativo import HistoricoAtivo


CAMPOS_HISTORICO = {
    "usuario_responsavel": "Responsável",
    "setor": "Setor",
    "status": "Status",
    "localizacao": "Localização",
}


class HistoricoAtivoRepository:
    @staticmethod
    def registrar(
        db: Session,
        *,
        ativo_id: int,
        campo: str,
        valor_anterior: Optional[str],
        valor_novo: Optional[str],
    ) -> HistoricoAtivo:
        registro = HistoricoAtivo(
            ativo_id=ativo_id,
            campo=campo,
            valor_anterior=valor_anterior,
            valor_novo=valor_novo,
            data_alteracao=datetime.utcnow(),
        )
        db.add(registro)
        return registro

    @staticmethod
    def listar_por_ativo(db: Session, ativo_id: int) -> List[HistoricoAtivo]:
        return (
            db.query(HistoricoAtivo)
            .filter(HistoricoAtivo.ativo_id == ativo_id)
            .order_by(HistoricoAtivo.data_alteracao.desc())
            .all()
        )
