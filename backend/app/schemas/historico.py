from datetime import datetime
from pydantic import BaseModel

# Schema base para os dados comuns
class HistoricoMovimentacaoBase(BaseModel):
    item_id: int
    tipo: str  # "ENTRADA" ou "SAIDA"
    quantidade_alterada: int
    justificativa: str

    class Config:
        from_attributes = True

# Usado para quando formos criar um registro via Service
class HistoricoMovimentacaoCreate(HistoricoMovimentacaoBase):
    pass

# Schema completo que o banco retorna (incluindo ID e Data)
class HistoricoMovimentacaoResponse(HistoricoMovimentacaoBase):
    id: int
    data_movimentacao: datetime