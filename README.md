# SIGAT — Sistema Integrado de Gestão de Ativos de TI

Sistema interno para inventário de equipamentos, controle de almoxarifado e gestão operacional de TI.

| Componente | Versão atual | Stack |
|------------|--------------|-------|
| **Backend** | `1.0.0` | FastAPI, SQLAlchemy, PostgreSQL, Alembic |
| **Frontend** | `1.0.0` | React 18, Vite, TypeScript |

Versão no formato **`MAJOR.MINOR.PATCH`**: fase do plano = MINOR · produção = MAJOR 1. Ver [docs/VERSIONAMENTO.md](docs/VERSIONAMENTO.md).

## Estrutura do repositório

```
sigat/
├── backend/          # API REST (FastAPI)
├── frontend/         # Painel web (React)
├── docs/             # Documentação e plano de evolução
└── README.md         # Este arquivo
```

## Documentação

| Documento | Conteúdo |
|-----------|----------|
| [docs/PLANO.md](docs/PLANO.md) | Roadmap por fases com metas de versão |
| [docs/VERSIONAMENTO.md](docs/VERSIONAMENTO.md) | Política de versionamento (front e back) |
| [backend/README_BACKEND.md](backend/README_BACKEND.md) | Arquitetura técnica do backend |
| [docs/BACKUP.md](docs/BACKUP.md) | Procedimento de backup do PostgreSQL |
| [backend/CHANGELOG.md](backend/CHANGELOG.md) | Histórico de releases do backend |
| [frontend/CHANGELOG.md](frontend/CHANGELOG.md) | Histórico de releases do frontend |

## Início rápido

### 1. Banco de dados

```bash
cd backend
docker compose up -d
```

PostgreSQL na porta **5434** (`sigat_db` / `postgres` / `rootpassword`).

### 2. Backend

```bash
cd backend
pip install -r requirements.txt
alembic -c alembic.ini upgrade head
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

- API: http://localhost:8000
- Docs: http://localhost:8000/docs
- Versão: http://localhost:8000/version

### 3. Frontend

```bash
cd frontend
npm install
npm run dev
```

- Painel: http://localhost:5173

## Compatibilidade entre versões

O frontend **1.0.x** é compatível com o backend **1.0.x** (mesmo MAJOR).

## Status atual (1.0.0)

**Leitura:** produção · go-live · uso contínuo na empresa.

**Funcional:** inventário, estoque, busca/filtros, export CSV, dashboard, históricos, alertas.

**Próximo passo:** uso diário + backups semanais ([docs/BACKUP.md](docs/BACKUP.md)).
