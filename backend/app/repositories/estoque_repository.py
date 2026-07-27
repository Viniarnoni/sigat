from typing import List, Optional

from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.repositories.base import CRUDBase
from app.models.estoque import Estoque
from app.schemas.estoque import EstoqueCreate

class CRUDEstoque(CRUDBase[Estoque]):
    def get_by_item(self, db: Session, item: str) -> Estoque:
        return db.query(self.model).filter(self.model.item.ilike(item)).first()

    def create(self, db: Session, obj_in: EstoqueCreate) -> Estoque:
        db_obj = Estoque(
            item=obj_in.item,
            quantidade=obj_in.quantidade,
            estoque_minimo=obj_in.estoque_minimo,
            descricao=obj_in.descricao,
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
        alerta_reposicao: Optional[bool] = None,
        skip: int = 0,
        limit: int = 500,
    ) -> List[Estoque]:
        query = db.query(self.model)
        if q:
            termo = f"%{q}%"
            query = query.filter(
                or_(self.model.item.ilike(termo), self.model.descricao.ilike(termo))
            )
        if alerta_reposicao is True:
            query = query.filter(self.model.quantidade <= self.model.estoque_minimo)
        elif alerta_reposicao is False:
            query = query.filter(self.model.quantidade > self.model.estoque_minimo)
        return query.order_by(self.model.item).offset(skip).limit(limit).all()

estoque_repository = CRUDEstoque(Estoque)
