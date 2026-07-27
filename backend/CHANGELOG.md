# Changelog — Backend SIGAT

Formato: [Keep a Changelog](https://keepachangelog.com/pt-BR/1.0.0/).  
Versionamento: [docs/VERSIONAMENTO.md](../docs/VERSIONAMENTO.md)

## [Não publicado]

---

## [1.1.1] - 2026-07-27

> MAJOR=1 · MINOR=1 · PATCH=1

### Adicionado
- Campo `status_anterior` em ordens de serviço — restaura status original do ativo ao concluir/cancelar OS
- Script `scripts/start.ps1` para reiniciar o backend sem conflito de porta

### Corrigido
- Sincronização de status do ativo ao abrir/concluir OS (ativo voltava incorretamente para `EM_USO`)
- PATCH de estoque aceita `estoque_minimo` editável

---

## [1.1.0] - 2026-07-27

> MAJOR=1 (produção) · MINOR=1 (manutenção) · PATCH=0

### Adicionado
- Módulo de ordens de serviço (`/api/v1/manutencao`)
- Vínculo OS ↔ ativo com sincronização automática de status
- Histórico de status do ativo ao abrir/concluir OS
- Contador `ordens_abertas` no dashboard

---

## [1.0.0] - 2026-07-27

> MAJOR=1 (produção) · MINOR=0 · PATCH=0 — go-live

### Adicionado
- Endpoint `GET /api/v1/dashboard/resumo` com totais e alertas
- Testes automatizados dos endpoints `/`, `/health` e `/version`
- Script de seed (`scripts/seed_dados_iniciais.py`)
- Migration: coluna `descricao` na tabela estoque

### Corrigido
- `requirements.txt` reescrito em UTF-8

---

## [0.3.0] - 2026-07-27

> MAJOR=0 (dev) · MINOR=3 (tipos, garantia, histórico) · PATCH=0

### Adicionado
- Campos: tipo, localização, data_aquisicao, data_garantia
- Tabela e API de histórico de alterações de ativos
- Filtro por tipo na listagem e export CSV
- Validação de patrimônio duplicado

---

## [0.2.0] - 2026-07-27

> MAJOR=0 (dev) · MINOR=2 (busca, export, alertas) · PATCH=0

### Adicionado
- Busca e filtros na listagem de ativos (q, status, setor)
- Busca e filtro de alerta na listagem de estoque
- Export CSV de ativos (`GET /ativos/export`)
- Export CSV de estoque (`GET /estoque/export`)
- Utilitário `app/utils/export.py` com BOM UTF-8 para Excel

### Alterado
- Listagens retornam até 500 registros por padrão
- Resposta de estoque inclui `alerta_reposicao` explicitamente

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
