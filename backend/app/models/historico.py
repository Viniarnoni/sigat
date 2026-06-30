from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from app.core.database import Base

class HistoricoMovimentacao(Base):
    __tablename__ = "historico_movimentacoes"

    id = Column(Integer, primary_key=True, index=True)
    item_id = Column(Integer, ForeignKey("estoque.id", ondelete="CASCADE"), nullable=False)
    tipo = Column(String, nullable=False)  # "ENTRADA" ou "SAIDA"
    quantidade_alterada = Column(Integer, nullable=False)
    justificativa = Column(String, nullable=False)
    data_movimentacao = Column(DateTime, default=datetime.utcnow)