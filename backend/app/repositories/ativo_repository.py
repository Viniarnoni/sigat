import datetime
import random
from app.models.ativo import Ativo
from app.schemas.ativo import AtivoCreate, AtivoUpdate
from app.repositories.base import CRUDBase
from sqlalchemy.orm import Session

class AtivoRepository(CRUDBase[Ativo]):
    def create(self, db: Session, *, obj_in: AtivoCreate) -> Ativo:
        # Se o patrimonio vier vazio (como o frontend prometeu), o servidor gera um automático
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
            observacoes=obj_in.observacoes
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

ativo_repository = AtivoRepository(Ativo)
