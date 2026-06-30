from sqlalchemy import Column, Integer, String, Text
from app.core.database import Base

class Estoque(Base):
    __tablename__ = "estoque"

    id = Column(Integer, primary_key=True, index=True)
    item = Column(String, nullable=False)
    quantidade = Column(Integer, default=0)
    estoque_minimo = Column(Integer, default=5)
    descricao = Column(Text, nullable=True)

    @property
    def alerta_reposicao(self) -> bool:
        return self.quantidade <= self.estoque_minimo
