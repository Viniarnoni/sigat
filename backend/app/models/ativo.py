from datetime import date, datetime

from sqlalchemy import Column, Date, DateTime, ForeignKey, Integer, String, Text

from app.core.database import Base


class Ativo(Base):
    __tablename__ = "ativos"

    id = Column(Integer, primary_key=True, index=True)
    patrimonio = Column(String, unique=True, index=True, nullable=True)
    tipo = Column(String, default="NOTEBOOK", nullable=False)
    equipamento = Column(String, nullable=False)
    usuario_responsavel = Column(String, nullable=True)
    setor = Column(String, nullable=False)
    localizacao = Column(String, nullable=True)
    status = Column(String, default="EM_USO")
    data_aquisicao = Column(Date, nullable=True)
    data_garantia = Column(Date, nullable=True)
    processador = Column(String, nullable=True)
    memoria_ram = Column(String, nullable=True)
    armazenamento = Column(String, nullable=True)
    placa_grafica = Column(String, nullable=True)
    observacoes = Column(Text, nullable=True)


class HistoricoAtivo(Base):
    __tablename__ = "historico_ativos"

    id = Column(Integer, primary_key=True, index=True)
    ativo_id = Column(Integer, ForeignKey("ativos.id", ondelete="CASCADE"), nullable=False)
    campo = Column(String, nullable=False)
    valor_anterior = Column(String, nullable=True)
    valor_novo = Column(String, nullable=True)
    data_alteracao = Column(DateTime, default=datetime.utcnow)
