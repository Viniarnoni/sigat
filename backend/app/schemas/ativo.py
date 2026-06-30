from pydantic import BaseModel, Field, AliasChoices
from typing import Optional

class AtivoBase(BaseModel):
    patrimonio: Optional[str] = None
    equipamento: str
    responsavel: str = Field(..., validation_alias=AliasChoices("usuario_responsavel", "responsavel"))
    setor: str
    status: str
    processador: Optional[str] = None
    memoria_ram: Optional[str] = None
    armazenamento: Optional[str] = None
    observacoes: Optional[str] = None

class AtivoCreate(AtivoBase):
    pass

class AtivoUpdate(BaseModel):
    patrimonio: Optional[str] = None
    equipamento: Optional[str] = None
    responsavel: Optional[str] = Field(None, validation_alias=AliasChoices("usuario_responsavel", "responsavel"))
    setor: Optional[str] = None
    status: Optional[str] = None
    processador: Optional[str] = None
    memoria_ram: Optional[str] = None
    armazenamento: Optional[str] = None
    observacoes: Optional[str] = None

class AtivoInDBBase(AtivoBase):
    id: int

    class Config:
        from_attributes = True
        populate_by_name = True 

class Ativo(AtivoInDBBase):
    pass

AtivoResponse = Ativo
