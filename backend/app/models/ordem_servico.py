from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text

from app.core.database import Base

STATUS_OS_ABERTOS = {"ABERTA", "EM_ANDAMENTO"}


class OrdemServico(Base):
    __tablename__ = "ordens_servico"

    id = Column(Integer, primary_key=True, index=True)
    ativo_id = Column(Integer, ForeignKey("ativos.id", ondelete="CASCADE"), nullable=False)
    titulo = Column(String, nullable=False)
    descricao = Column(Text, nullable=True)
    status = Column(String, default="ABERTA", nullable=False)
    prioridade = Column(String, default="MEDIA", nullable=False)
    responsavel = Column(String, nullable=True)
    solucao = Column(Text, nullable=True)
    status_anterior = Column(String, nullable=True)
    data_abertura = Column(DateTime, default=datetime.utcnow, nullable=False)
    data_conclusao = Column(DateTime, nullable=True)
