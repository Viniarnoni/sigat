# ============================================================
# SIGAT - Sistema Integrado de Gestão de Ativos de TI
# Arquivo: app/repositories/estoque_repository.py
# Propósito: Operações diretas de CRUD da tabela estoque no banco
# ============================================================

from sqlalchemy.orm import Session
from app.repositories.base import CRUDBase
from app.models.estoque import Estoque
from app.schemas.estoque import EstoqueCreate

class CRUDEstoque(CRUDBase[Estoque]):
    # Busca um item pelo nome ignorando maiúsculas e minúsculas
    def get_by_item(self, db: Session, item: str) -> Estoque:
        return db.query(self.model).filter(self.model.item.ilike(item)).first()

    # Mapeia e insere o objeto mapeado na tabela do PostgreSQL
    def create(self, db: Session, obj_in: EstoqueCreate) -> Estoque:
        db_obj = Estoque(
            item=obj_in.item,
            quantidade=obj_in.quantidade,
            estoque_minimo=obj_in.estoque_minimo,
            descricao=obj_in.descricao  # 👈 AGORA A DESCRIÇÃO É SALVA!
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

estoque_repository = CRUDEstoque(Estoque)
