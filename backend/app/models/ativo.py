from sqlalchemy import Column, Integer, String
# Ajustado para importar de core.database que é onde está sua estrutura do banco de dados
from app.core.database import Base 

class Ativo(Base):
    __tablename__ = "ativos"

    id = Column(Integer, primary_key=True, index=True)
    patrimonio = Column(String, unique=True, index=True)
    equipamento = Column(String, index=True)
    usuario_responsavel = Column(String, index=True)
    setor = Column(String, index=True)
    status = Column(String, index=True)
    processador = Column(String, nullable=True)
    memoria_ram = Column(String, nullable=True)
    armazenamento = Column(String, nullable=True)
    observacoes = Column(String, nullable=True)
