from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class OrdemServicoBase(BaseModel):
    ativo_id: int
    titulo: str = Field(min_length=1, max_length=200)
    descricao: Optional[str] = None
    prioridade: str = "MEDIA"
    responsavel: Optional[str] = None


class OrdemServicoCreate(OrdemServicoBase):
    pass


class OrdemServicoUpdate(BaseModel):
    titulo: Optional[str] = Field(default=None, min_length=1, max_length=200)
    descricao: Optional[str] = None
    prioridade: Optional[str] = None
    responsavel: Optional[str] = None
    status: Optional[str] = None
    solucao: Optional[str] = None


class OrdemServicoStatusUpdate(BaseModel):
    status: str
    solucao: Optional[str] = None


class OrdemServicoResponse(OrdemServicoBase):
    id: int
    status: str
    solucao: Optional[str] = None
    data_abertura: datetime
    data_conclusao: Optional[datetime] = None
    ativo_patrimonio: Optional[str] = None
    ativo_equipamento: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)
