import datetime
import random
from typing import List, Optional

from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models.ativo import Ativo
from app.schemas.ativo import AtivoCreate
from app.repositories.base import CRUDBase

class AtivoRepository(CRUDBase[Ativo]):
    def create(self, db: Session, *, obj_in: AtivoCreate) -> Ativo:
        patrimonio_final = obj_in.patrimonio
        if not patrimonio_final:
            ano_mes_dia = datetime.datetime.now().strftime("%Y%m%d")
            num_aleatorio = random.randint(100, 999)
            patrimonio_final = f"PAT-{ano_mes_dia}-{num_aleatorio}"

        db_obj = Ativo(
            patrimonio=patrimonio_final,
            equipamento=obj_in.equipamento,
            usuario_responsavel=obj_in.usuario_responsavel,
            setor=obj_in.setor,
            status=obj_in.status,
            processador=obj_in.processador,
            memoria_ram=obj_in.memoria_ram,
            armazenamento=obj_in.armazenamento,
            placa_grafica=obj_in.placa_grafica,
            observacoes=obj_in.observacoes,
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def buscar(
        self,
        db: Session,
        *,
        q: Optional[str] = None,
        status: Optional[str] = None,
        setor: Optional[str] = None,
        skip: int = 0,
        limit: int = 500,
    ) -> List[Ativo]:
        query = db.query(self.model)
        if q:
            termo = f"%{q}%"
            query = query.filter(
                or_(
                    self.model.patrimonio.ilike(termo),
                    self.model.equipamento.ilike(termo),
                    self.model.usuario_responsavel.ilike(termo),
                    self.model.setor.ilike(termo),
                )
            )
        if status:
            query = query.filter(self.model.status == status)
        if setor:
            query = query.filter(self.model.setor.ilike(f"%{setor}%"))
        return query.order_by(self.model.id.desc()).offset(skip).limit(limit).all()

ativo_repository = AtivoRepository(Ativo)
