import sys
import os
sys.path.insert(0, "C:\\sigat\\backend")

from app.core.database import Base
from app.models.usuario import Usuario
from app.models.ativo import Ativo
from app.models.estoque import Estoque
from .historico import HistoricoMovimentacao
