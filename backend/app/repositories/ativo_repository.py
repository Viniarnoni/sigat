from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.ativo import Ativo
from app.schemas.ativo import AtivoCreate, AtivoUpdate

class AtivoRepository:
    def get(self, db: Session, id: int):
        return db.query(Ativo).filter(Ativo.id == id).first()

    def get_multi(self, db: Session, skip: int = 0, limit: int = 100):
        return db.query(Ativo).offset(skip).limit(limit).all()

    def create(self, db: Session, *, obj_in: AtivoCreate) -> Ativo:
        codigo_patrimonio = obj_in.patrimonio
        if not codigo_patrimonio:
            max_id = db.query(func.max(Ativo.id)).scalar() or 0
            proximo_numero = max_id + 1
            codigo_patrimonio = f"PAT-{proximo_numero:04d}"

        db_obj = Ativo(
            patrimonio=codigo_patrimonio,
            equipamento=obj_in.equipamento,
            usuario_responsavel=obj_in.responsavel,
            setor=obj_in.setor,
            status=obj_in.status,
            processador=obj_in.processador,
            memoria_ram=obj_in.memoria_ram,
            armazenamento=obj_in.armazenamento,
            observacoes=obj_in.observacoes
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update(self, db: Session, *, db_obj: Ativo, obj_in: AtivoUpdate) -> Ativo:
        update_data = obj_in.model_dump(exclude_unset=True)
        if "responsavel" in update_data:
            db_obj.usuario_responsavel = update_data.pop("responsavel")
            
        for field in update_data:
            setattr(db_obj, field, update_data[field])
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def remove(self, db: Session, *, id: int) -> Ativo:
        obj = db.query(Ativo).get(id)
        db.delete(obj)
        db.commit()
        return obj

ativo_repository = AtivoRepository()
