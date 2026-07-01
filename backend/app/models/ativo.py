from sqlalchemy import Column, Integer, String
# Ajustado para usar o arquivo database dentro da sua pasta core:
from app.core.database import Base

class Ativo(Base):
    __tablename__ = "ativos"

    id = Column(Integer, primary_key=True, index=True)
    patrimonio = Column(String, unique=True, index=True, nullable=True)
    equipamento = Column(String, nullable=False)
    usuario_responsavel = Column(String, nullable=True)
    setor = Column(String, nullable=False)
    status = Column(String, default="EM_USO")
    processador = Column(String, nullable=True)
    memoria_ram = Column(String, nullable=True)
    armazenamento = Column(String, nullable=True)
    placa_grafica = Column(String, nullable=True)
    observacoes = Column(String, nullable=True)
