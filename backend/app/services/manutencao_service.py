from datetime import datetime
from typing import Optional

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.ordem_servico import STATUS_OS_ABERTOS, OrdemServico
from app.repositories.ativo_repository import ativo_repository
from app.repositories.historico_ativo_repository import HistoricoAtivoRepository
from app.repositories.ordem_servico_repository import ordem_servico_repository
from app.schemas.ordem_servico import (
    OrdemServicoCreate,
    OrdemServicoResponse,
    OrdemServicoStatusUpdate,
    OrdemServicoUpdate,
)

PRIORIDADES = {"BAIXA", "MEDIA", "ALTA"}
STATUS_VALIDOS = {"ABERTA", "EM_ANDAMENTO", "CONCLUIDA", "CANCELADA"}


class ManutencaoService:
    def _para_response(self, db: Session, os: OrdemServico) -> OrdemServicoResponse:
        ativo = ativo_repository.get(db, id=os.ativo_id)
        return OrdemServicoResponse(
            id=os.id,
            ativo_id=os.ativo_id,
            titulo=os.titulo,
            descricao=os.descricao,
            prioridade=os.prioridade,
            responsavel=os.responsavel,
            status=os.status,
            solucao=os.solucao,
            data_abertura=os.data_abertura,
            data_conclusao=os.data_conclusao,
            ativo_patrimonio=ativo.patrimonio if ativo else None,
            ativo_equipamento=ativo.equipamento if ativo else None,
        )

    def _count_abertas_ativo(
        self, db: Session, ativo_id: int, os_ref: Optional[OrdemServico] = None
    ) -> int:
        ordens = db.query(OrdemServico).filter(OrdemServico.ativo_id == ativo_id).all()
        total = 0
        for ordem in ordens:
            status = os_ref.status if os_ref and ordem.id == os_ref.id else ordem.status
            if status in STATUS_OS_ABERTOS:
                total += 1
        return total

    def _status_apos_os(self, db: Session, ativo_id: int, os_ref: Optional[OrdemServico] = None) -> str:
        abertas = self._count_abertas_ativo(db, ativo_id, os_ref=os_ref)
        if abertas > 0:
            return "MANUTENCAO"
        if os_ref and os_ref.status_anterior:
            return os_ref.status_anterior
        ordem = (
            db.query(OrdemServico)
            .filter(
                OrdemServico.ativo_id == ativo_id,
                OrdemServico.status_anterior.isnot(None),
                ~OrdemServico.status.in_(STATUS_OS_ABERTOS),
            )
            .order_by(OrdemServico.id.desc())
            .first()
        )
        if ordem and ordem.status_anterior:
            return ordem.status_anterior
        return "EM_USO"

    def _sincronizar_status_ativo(
        self, db: Session, ativo_id: int, os_ref: Optional[OrdemServico] = None
    ) -> None:
        ativo = ativo_repository.get(db, id=ativo_id)
        if not ativo:
            return
        novo_status = self._status_apos_os(db, ativo_id, os_ref=os_ref)
        if ativo.status != novo_status:
            HistoricoAtivoRepository.registrar(
                db,
                ativo_id=ativo_id,
                campo="status",
                valor_anterior=ativo.status,
                valor_novo=novo_status,
            )
            ativo.status = novo_status

    def _validar_ativo(self, db: Session, ativo_id: int) -> None:
        if not ativo_repository.get(db, id=ativo_id):
            raise HTTPException(status_code=404, detail="Ativo não localizado.")

    def _validar_status(self, status_os: str) -> None:
        if status_os not in STATUS_VALIDOS:
            raise HTTPException(
                status_code=400,
                detail=f"Status inválido. Use: {', '.join(sorted(STATUS_VALIDOS))}",
            )

    def criar(self, db: Session, dados: OrdemServicoCreate) -> OrdemServicoResponse:
        self._validar_ativo(db, dados.ativo_id)
        if dados.prioridade not in PRIORIDADES:
            raise HTTPException(status_code=400, detail="Prioridade inválida.")

        ativo = ativo_repository.get(db, id=dados.ativo_id)
        status_ant = None if ativo.status == "MANUTENCAO" else ativo.status
        os = ordem_servico_repository.create(db, obj_in=dados, status_anterior=status_ant)
        self._sincronizar_status_ativo(db, dados.ativo_id, os_ref=os)
        db.commit()
        db.refresh(os)
        return self._para_response(db, os)

    def listar(
        self,
        db: Session,
        *,
        q: Optional[str] = None,
        status: Optional[str] = None,
        ativo_id: Optional[int] = None,
        prioridade: Optional[str] = None,
        skip: int = 0,
        limit: int = 500,
    ):
        ordens = ordem_servico_repository.buscar(
            db, q=q, status=status, ativo_id=ativo_id, prioridade=prioridade, skip=skip, limit=limit
        )
        return [self._para_response(db, os) for os in ordens]

    def obter(self, db: Session, os_id: int) -> OrdemServicoResponse:
        os = ordem_servico_repository.get(db, id=os_id)
        if not os:
            raise HTTPException(status_code=404, detail="Ordem de serviço não localizada.")
        return self._para_response(db, os)

    def atualizar(self, db: Session, os_id: int, dados: OrdemServicoUpdate) -> OrdemServicoResponse:
        os = ordem_servico_repository.get(db, id=os_id)
        if not os:
            raise HTTPException(status_code=404, detail="Ordem de serviço não localizada.")

        update_data = dados.model_dump(exclude_unset=True)
        if "prioridade" in update_data and update_data["prioridade"] not in PRIORIDADES:
            raise HTTPException(status_code=400, detail="Prioridade inválida.")
        if "status" in update_data:
            self._validar_status(update_data["status"])
            if update_data["status"] in {"CONCLUIDA", "CANCELADA"}:
                os.data_conclusao = datetime.utcnow()
            else:
                os.data_conclusao = None

        for key, value in update_data.items():
            setattr(os, key, value)

        self._sincronizar_status_ativo(db, os.ativo_id, os_ref=os)
        db.commit()
        db.refresh(os)
        return self._para_response(db, os)

    def atualizar_status(
        self, db: Session, os_id: int, dados: OrdemServicoStatusUpdate
    ) -> OrdemServicoResponse:
        return self.atualizar(
            db, os_id, OrdemServicoUpdate(status=dados.status, solucao=dados.solucao)
        )

    def deletar(self, db: Session, os_id: int) -> bool:
        os = ordem_servico_repository.get(db, id=os_id)
        if not os:
            return False
        ativo_id = os.ativo_id
        db.delete(os)
        db.commit()
        self._sincronizar_status_ativo(db, ativo_id)
        db.commit()
        return True


manutencao_service = ManutencaoService()
