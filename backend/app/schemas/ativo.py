from pydantic import BaseModel
from typing import Optional

class AtivoBase(BaseModel):
    patrimonio: Optional[str] = None
    equipamento: str
    usuario_responsavel: Optional[str] = None
    setor: str
    status: str = "EM_USO"
    processador: Optional[str] = None
    memoria_ram: Optional[str] = None
    armazenamento: Optional[str] = None
    placa_grafica: Optional[str] = None
    observacoes: Optional[str] = None

class AtivoCreate(AtivoBase):
    pass

class AtivoUpdate(AtivoBase):
    pass

class AtivoResponse(AtivoBase):
    id: int

    class Config:
        from_attributes = True
