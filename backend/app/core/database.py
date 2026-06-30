from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

# Cria o motor de conexão com o banco
engine = create_engine(settings.DATABASE_URL)

# Cria a fábrica de sessões (conexões temporárias para buscar/salvar dados)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Classe base para os Models do banco de dados
Base = declarative_base()

# Função utilitária (Dependency Injection) para abrir e fechar a conexão por requisição
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
