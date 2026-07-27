from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class AtivoBase(BaseModel):
    patrimonio: Optional[str] = None
    tipo: str = "NOTEBOOK"
    equipamento: str
    usuario_responsavel: Optional[str] = None
    setor: str
    localizacao: Optional[str] = None
    status: str = "EM_USO"
    data_aquisicao: Optional[date] = None
    data_garantia: Optional[date] = None
    processador: Optional[str] = None
    memoria_ram: Optional[str] = None
    armazenamento: Optional[str] = None
    placa_grafica: Optional[str] = None
    observacoes: Optional[str] = None


class AtivoCreate(AtivoBase):
    pass


class AtivoUpdate(BaseModel):
    patrimonio: Optional[str] = None
    tipo: Optional[str] = None
    equipamento: Optional[str] = None
    usuario_responsavel: Optional[str] = None
    setor: Optional[str] = None
    localizacao: Optional[str] = None
    status: Optional[str] = None
    data_aquisicao: Optional[date] = None
    data_garantia: Optional[date] = None
    processador: Optional[str] = None
    memoria_ram: Optional[str] = None
    armazenamento: Optional[str] = None
    placa_grafica: Optional[str] = None
    observacoes: Optional[str] = None


class AtivoResponse(AtivoBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


class HistoricoAtivoResponse(BaseModel):
    id: int
    ativo_id: int
    campo: str
    valor_anterior: Optional[str] = None
    valor_novo: Optional[str] = None
    data_alteracao: datetime

    model_config = ConfigDict(from_attributes=True)
