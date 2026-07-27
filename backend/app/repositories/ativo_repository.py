import datetime
import random
from typing import List, Optional

from fastapi import HTTPException, status
from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models.ativo import Ativo
from app.repositories.base import CRUDBase
from app.schemas.ativo import AtivoCreate


class AtivoRepository(CRUDBase[Ativo]):
    def get_by_patrimonio(self, db: Session, patrimonio: str) -> Optional[Ativo]:
        return db.query(self.model).filter(self.model.patrimonio == patrimonio).first()

    def create(self, db: Session, *, obj_in: AtivoCreate) -> Ativo:
        patrimonio_final = obj_in.patrimonio
        if patrimonio_final and self.get_by_patrimonio(db, patrimonio_final):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Patrimônio '{patrimonio_final}' já está cadastrado.",
            )
        if not patrimonio_final:
            for _ in range(5):
                ano_mes_dia = datetime.datetime.now().strftime("%Y%m%d")
                num_aleatorio = random.randint(100, 999)
                candidato = f"PAT-{ano_mes_dia}-{num_aleatorio}"
                if not self.get_by_patrimonio(db, candidato):
                    patrimonio_final = candidato
                    break

        db_obj = Ativo(
            patrimonio=patrimonio_final,
            tipo=obj_in.tipo,
            equipamento=obj_in.equipamento,
            usuario_responsavel=obj_in.usuario_responsavel,
            setor=obj_in.setor,
            localizacao=obj_in.localizacao,
            status=obj_in.status,
            data_aquisicao=obj_in.data_aquisicao,
            data_garantia=obj_in.data_garantia,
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
        tipo: Optional[str] = None,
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
                    self.model.localizacao.ilike(termo),
                )
            )
        if tipo:
            query = query.filter(self.model.tipo == tipo)
        if status:
            query = query.filter(self.model.status == status)
        if setor:
            query = query.filter(self.model.setor.ilike(f"%{setor}%"))
        return query.order_by(self.model.id.desc()).offset(skip).limit(limit).all()


ativo_repository = AtivoRepository(Ativo)
