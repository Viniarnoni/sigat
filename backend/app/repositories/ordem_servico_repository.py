from typing import List, Optional

from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models.ativo import Ativo
from app.models.ordem_servico import STATUS_OS_ABERTOS, OrdemServico
from app.schemas.ordem_servico import OrdemServicoCreate


class OrdemServicoRepository:
    def get(self, db: Session, id: int) -> Optional[OrdemServico]:
        return db.query(OrdemServico).filter(OrdemServico.id == id).first()

    def create(
        self, db: Session, *, obj_in: OrdemServicoCreate, status_anterior: Optional[str] = None
    ) -> OrdemServico:
        db_obj = OrdemServico(
            ativo_id=obj_in.ativo_id,
            titulo=obj_in.titulo,
            descricao=obj_in.descricao,
            prioridade=obj_in.prioridade,
            responsavel=obj_in.responsavel,
            status="ABERTA",
            status_anterior=status_anterior,
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def count_abertas_por_ativo(self, db: Session, ativo_id: int) -> int:
        return (
            db.query(OrdemServico)
            .filter(
                OrdemServico.ativo_id == ativo_id,
                OrdemServico.status.in_(STATUS_OS_ABERTOS),
            )
            .count()
        )

    def buscar(
        self,
        db: Session,
        *,
        q: Optional[str] = None,
        status: Optional[str] = None,
        ativo_id: Optional[int] = None,
        prioridade: Optional[str] = None,
        skip: int = 0,
        limit: int = 500,
    ) -> List[OrdemServico]:
        query = db.query(OrdemServico)
        if q:
            termo = f"%{q}%"
            query = query.join(Ativo, OrdemServico.ativo_id == Ativo.id).filter(
                or_(
                    OrdemServico.titulo.ilike(termo),
                    OrdemServico.descricao.ilike(termo),
                    OrdemServico.responsavel.ilike(termo),
                    Ativo.patrimonio.ilike(termo),
                    Ativo.equipamento.ilike(termo),
                )
            )
        if status:
            query = query.filter(OrdemServico.status == status)
        if ativo_id:
            query = query.filter(OrdemServico.ativo_id == ativo_id)
        if prioridade:
            query = query.filter(OrdemServico.prioridade == prioridade)
        return (
            query.order_by(OrdemServico.data_abertura.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def count_abertas(self, db: Session) -> int:
        return (
            db.query(OrdemServico)
            .filter(OrdemServico.status.in_(STATUS_OS_ABERTOS))
            .count()
        )


ordem_servico_repository = OrdemServicoRepository()
