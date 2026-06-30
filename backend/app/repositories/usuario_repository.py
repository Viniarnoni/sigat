from sqlalchemy.orm import Session
from app.repositories.base import CRUDBase
from app.models.usuario import Usuario
from app.schemas.usuario import UsuarioCreate
from app.core.security import get_password_hash

class CRUDUsuario(CRUDBase[Usuario]):
    def get_by_email(self, db: Session, email: str) -> Usuario:
        return db.query(self.model).filter(self.model.email == email).first()

    def create(self, db: Session, obj_in: UsuarioCreate) -> Usuario:
        db_obj = Usuario(
            nome=obj_in.nome,
            email=obj_in.email,
            setor=obj_in.setor,
            role=obj_in.role,
            senha_hash=get_password_hash(obj_in.senha) # Regra 3: Hash na senha!
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

usuario_repository = CRUDUsuario(Usuario)
