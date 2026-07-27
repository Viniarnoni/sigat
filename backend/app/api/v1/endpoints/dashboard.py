from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.dashboard import DashboardResumo
from app.services.dashboard_service import dashboard_service

router = APIRouter()


@router.get("/resumo", response_model=DashboardResumo)
def obter_resumo(db: Session = Depends(get_db)):
    return dashboard_service.resumo(db)
