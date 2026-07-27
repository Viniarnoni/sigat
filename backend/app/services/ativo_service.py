from typing import Optional

from sqlalchemy.orm import Session

from app.repositories.ativo_repository import ativo_repository
from app.schemas.ativo import AtivoCreate, AtivoUpdate
from app.utils.export import gerar_csv


class AtivoService:
    def cadastrar_ativo(self, db: Session, ativo_in: AtivoCreate):
        return ativo_repository.create(db, obj_in=ativo_in)

    def listar_ativos(
        self,
        db: Session,
        *,
        q: Optional[str] = None,
        status: Optional[str] = None,
        setor: Optional[str] = None,
        skip: int = 0,
        limit: int = 500,
    ):
        return ativo_repository.buscar(
            db, q=q, status=status, setor=setor, skip=skip, limit=limit
        )

    def exportar_csv(
        self,
        db: Session,
        *,
        q: Optional[str] = None,
        status: Optional[str] = None,
        setor: Optional[str] = None,
    ):
        ativos = self.listar_ativos(db, q=q, status=status, setor=setor, limit=5000)
        linhas = [
            {
                "patrimonio": a.patrimonio,
                "equipamento": a.equipamento,
                "responsavel": a.usuario_responsavel or "",
                "setor": a.setor,
                "status": a.status,
                "processador": a.processador or "",
                "memoria_ram": a.memoria_ram or "",
                "armazenamento": a.armazenamento or "",
                "placa_grafica": a.placa_grafica or "",
                "observacoes": a.observacoes or "",
            }
            for a in ativos
        ]
        return gerar_csv(linhas, "sigat-ativos.csv")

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
