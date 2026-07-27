# Changelog — Backend SIGAT

Formato: [Keep a Changelog](https://keepachangelog.com/pt-BR/1.0.0/).  
Versionamento: [docs/VERSIONAMENTO.md](../docs/VERSIONAMENTO.md)

## [Não publicado]

### Planejado (0.1.0 — Fase 1, MINOR=1)
- Autenticação JWT e proteção de rotas
- Correção de rotas duplicadas em `ativo.py`
- Configuração via `.env`

---

## [0.0.0] - 2026-07-27

> MAJOR=0 (dev) · MINOR=0 (baseline) · PATCH=0 (release inicial)

### Adicionado
- API FastAPI com prefixo `/api/v1`
- CRUD de ativos com geração automática de patrimônio
- CRUD de estoque com validação de quantidade
- Cadastro de usuários com hash PBKDF2
- Histórico de movimentações de estoque
- Endpoints `/version` e `/health`
- Migrações Alembic
- Docker Compose para PostgreSQL
- Arquivo `VERSION` e módulo `app.core.version`

### Limitações conhecidas
- Sem autenticação nas rotas
- Sem busca, filtros ou exportação
