from datetime import date

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.ativo import Ativo
from app.models.estoque import Estoque
from app.repositories.ordem_servico_repository import ordem_servico_repository
from app.schemas.dashboard import DashboardResumo


class DashboardService:
    def resumo(self, db: Session) -> DashboardResumo:
        hoje = date.today()
        total_ativos = db.query(func.count(Ativo.id)).scalar() or 0

        por_status = {
            status: qtd
            for status, qtd in db.query(Ativo.status, func.count(Ativo.id))
            .group_by(Ativo.status)
            .all()
        }
        por_tipo = {
            tipo: qtd
            for tipo, qtd in db.query(Ativo.tipo, func.count(Ativo.id))
            .group_by(Ativo.tipo)
            .all()
        }

        garantias_vencidas = (
            db.query(func.count(Ativo.id))
            .filter(Ativo.data_garantia.isnot(None), Ativo.data_garantia < hoje)
            .scalar()
            or 0
        )

        itens = db.query(Estoque).order_by(Estoque.item).all()
        baixo = [i.item for i in itens if i.alerta_reposicao]

        return DashboardResumo(
            total_ativos=total_ativos,
            ativos_por_status=por_status,
            ativos_por_tipo=por_tipo,
            garantias_vencidas=garantias_vencidas,
            total_itens_estoque=len(itens),
            alertas_reposicao=len(baixo),
            itens_estoque_baixo=baixo,
            ordens_abertas=ordem_servico_repository.count_abertas(db),
        )


dashboard_service = DashboardService()
