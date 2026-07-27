from pydantic import BaseModel
from typing import Optional

class EstoqueBase(BaseModel):
    item: str
    quantidade: int
    estoque_minimo: int = 5
    descricao: Optional[str] = None # 👈 Garante que esta linha está aqui

class EstoqueCreate(EstoqueBase):
    pass

class EstoqueResponse(EstoqueBase):
    id: int
    alerta_reposicao: bool

    class Config:
        from_attributes = True

class EstoqueUpdate(BaseModel):
    quantidade: Optional[int] = None
    estoque_minimo: Optional[int] = None
    justificativa: str | None = "Ajuste manual via painel"
