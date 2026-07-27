from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "SIGAT - Sistema Integrado de Gestão de Ativos de TI"
    API_V1_STR: str = "/api/v1"
    
    # Configurações do Banco de Dados (PostgreSQL)
    POSTGRES_SERVER: str = "127.0.0.1"
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "rootpassword"
    POSTGRES_DB: str = "sigat_db"
    
    @property
    def DATABASE_URL(self) -> str:
        return f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_SERVER}:5434/{self.POSTGRES_DB}"

    # Segurança (Gerados valores padrão para desenvolvimento)
    SECRET_KEY: str = "SUPER_SECRET_KEY_DASH_123_CHANGE_ME_IN_PRODUCTION"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 8  # 8 horas de sessão

    class Config:
        case_sensitive = True

settings = Settings()
