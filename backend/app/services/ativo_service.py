# ============================================================
# SIGAT - Sistema Integrado de Gestão de Ativos de TI
# Arquivo: app/services/ativo_service.py
# Propósito: Regras de negócio e validações do Módulo de Ativos
# ============================================================

from sqlalchemy.orm import Session
from app.repositories.ativo_repository import ativo_repository
from app.schemas.ativo import AtivoCreate, AtivoUpdate

class AtivoService:
    def cadastrar_ativo(self, db: Session, ativo_in: AtivoCreate):
        return ativo_repository.create(db, obj_in=ativo_in)

    def listar_ativos(self, db: Session, skip: int = 0, limit: int = 100):
        return ativo_repository.get_multi(db, skip=skip, limit=limit)

    def atualizar_ativo(self, db: Session, ativo_id: int, dados: AtivoUpdate):
        db_ativo = ativo_repository.get(db, id=ativo_id)
        if not db_ativo:
            return None
        
        update_data = dados.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_ativo, key, value)
            
        db.commit()
        db.refresh(db_ativo)
        return db_ativo

    def deletar_ativo(self, db: Session, ativo_id: int) -> bool:
        db_ativo = ativo_repository.get(db, id=ativo_id)
        if not db_ativo:
            return False
        
        db.delete(db_ativo)
        db.commit()
        return True

ativo_service = AtivoService()
