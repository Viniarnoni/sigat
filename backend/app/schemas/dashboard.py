from typing import Dict, List

from pydantic import BaseModel


class DashboardResumo(BaseModel):
    total_ativos: int
    ativos_por_status: Dict[str, int]
    ativos_por_tipo: Dict[str, int]
    garantias_vencidas: int
    total_itens_estoque: int
    alertas_reposicao: int
    itens_estoque_baixo: List[str]
    ordens_abertas: int = 0
