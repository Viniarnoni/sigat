from typing import Optional

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.ativo_repository import ativo_repository
from app.repositories.historico_ativo_repository import (
    CAMPOS_HISTORICO,
    HistoricoAtivoRepository,
)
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
        tipo: Optional[str] = None,
        status: Optional[str] = None,
        setor: Optional[str] = None,
        skip: int = 0,
        limit: int = 500,
    ):
        return ativo_repository.buscar(
            db, q=q, tipo=tipo, status=status, setor=setor, skip=skip, limit=limit
        )

    def exportar_csv(
        self,
        db: Session,
        *,
        q: Optional[str] = None,
        tipo: Optional[str] = None,
        status: Optional[str] = None,
        setor: Optional[str] = None,
    ):
        ativos = self.listar_ativos(
            db, q=q, tipo=tipo, status=status, setor=setor, limit=5000
        )
        linhas = [
            {
                "patrimonio": a.patrimonio,
                "tipo": a.tipo,
                "equipamento": a.equipamento,
                "responsavel": a.usuario_responsavel or "",
                "setor": a.setor,
                "localizacao": a.localizacao or "",
                "status": a.status,
                "data_aquisicao": str(a.data_aquisicao or ""),
                "data_garantia": str(a.data_garantia or ""),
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

        if "patrimonio" in update_data and update_data["patrimonio"]:
            existente = ativo_repository.get_by_patrimonio(db, update_data["patrimonio"])
            if existente and existente.id != ativo_id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Patrimônio '{update_data['patrimonio']}' já está cadastrado.",
                )

        for campo in CAMPOS_HISTORICO:
            if campo in update_data:
                antigo = getattr(db_ativo, campo)
                novo = update_data[campo]
                if str(antigo or "") != str(novo or ""):
                    HistoricoAtivoRepository.registrar(
                        db,
                        ativo_id=ativo_id,
                        campo=campo,
                        valor_anterior=str(antigo) if antigo is not None else None,
                        valor_novo=str(novo) if novo is not None else None,
                    )

        for key, value in update_data.items():
            setattr(db_ativo, key, value)

        db.commit()
        db.refresh(db_ativo)
        return db_ativo

    def listar_historico(self, db: Session, ativo_id: int):
        if not ativo_repository.get(db, id=ativo_id):
            raise HTTPException(status_code=404, detail="Ativo não localizado.")
        return HistoricoAtivoRepository.listar_por_ativo(db, ativo_id)

    def deletar_ativo(self, db: Session, ativo_id: int) -> bool:
        db_ativo = ativo_repository.get(db, id=ativo_id)
        if not db_ativo:
            return False

        db.delete(db_ativo)
        db.commit()
        return True


ativo_service = AtivoService()
