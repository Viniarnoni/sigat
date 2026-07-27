from fastapi import APIRouter
from app.api.v1.endpoints import ativo, dashboard, estoque, manutencao, usuario

api_router = APIRouter()

api_router.include_router(usuario.router, prefix="/usuarios", tags=["Usuarios"])
api_router.include_router(ativo.router, prefix="/ativos", tags=["Ativos"])
api_router.include_router(estoque.router, prefix="/estoque", tags=["Estoque de Consumiveis"])
api_router.include_router(dashboard.router, prefix="/dashboard", tags=["Dashboard"])
api_router.include_router(manutencao.router, prefix="/manutencao", tags=["Manutencao"])
