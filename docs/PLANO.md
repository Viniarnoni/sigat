# Plano de evolução — SIGAT

Documento de referência para uso interno na empresa.

**Versão do documento:** 1.1  
**Última atualização:** 2026-07-27

> Versionamento: [VERSIONAMENTO.md](VERSIONAMENTO.md) — cada casa do semver tem significado fixo.

---

## Esquema de versão

```
MAJOR . MINOR . PATCH
  0   .   N   .   Z
  │       │       └── correções (hotfix)
  │       └────────── fase N do plano
  └────────────────── 0=dev  ·  1=produção
```

| Versão | MAJOR | MINOR (fase) | PATCH |
|--------|-------|--------------|-------|
| **0.0.0** ← agora | dev | baseline | release inicial |
| 0.1.0 | dev | Fase 1 | — |
| 0.2.0 | dev | Fase 2 | — |
| 0.3.0 | dev | Fase 3 | — |
| **1.0.0** | **produção** | estável | go-live |

---

## Visão geral das fases

| Fase | Versão alvo | Prazo sugerido | Objetivo |
|------|-------------|----------------|----------|
| Baseline | **0.0.0** | ✅ Atual | MVP cadastro ativos + estoque |
| Fase 1 | **0.1.0** | 2 semanas | Uso seguro na empresa |
| Fase 2 | **0.2.0** | 2 semanas | Produtividade no dia a dia |
| Fase 3 | **0.3.0** | 2 semanas | Controle ampliado |
| Go-live | **1.0.0** | Após validação | Produção interna oficial |

Backend e frontend evoluem **juntos por fase** (mesmo MINOR), mas mantêm arquivos de versão separados.

---

## v0.0.0 — Baseline (atual)

> **Leitura:** MAJOR=0 (dev) · MINOR=0 (baseline) · PATCH=0 (release inicial)

### Backend 0.0.0

| Item | Status |
|------|--------|
| CRUD de ativos (`/api/v1/ativos`) | ✅ |
| CRUD de estoque (`/api/v1/estoque`) | ✅ |
| Cadastro de usuários (`/api/v1/usuarios`) | ✅ |
| Patrimônio automático (`PAT-YYYYMMDD-XXX`) | ✅ |
| Histórico de movimentação de estoque (API) | ✅ |
| Hash de senha (PBKDF2) | ✅ |
| Endpoints `/version` e `/health` | ✅ |
| Migrações Alembic | ✅ |

### Frontend 0.0.0

| Item | Status |
|------|--------|
| Tela de inventário de máquinas | ✅ |
| Tela de almoxarifado / consumíveis | ✅ |
| Cadastro, edição e exclusão | ✅ |
| Sidebar e navegação entre módulos | ✅ |
| Exibição de versão front + API | ✅ |
| Placeholders (Dashboard, Manutenção, Compras) | ✅ |

### Limitações conhecidas (0.0.0)

- Sem login — qualquer pessoa com acesso altera dados
- Sem busca ou filtros nas tabelas
- Sem exportação para Excel/CSV
- Alerta de estoque baixo existe no backend, não aparece na tela
- Rotas duplicadas em `ativo.py` (bug técnico)

---

## v0.1.0 — Fase 1: Uso seguro na empresa

> **Leitura:** MINOR sobe para **1** → Fase 1 concluída.

### Backend → 0.1.0

| # | Entrega | Prioridade |
|---|---------|------------|
| B1 | Login JWT (`POST /auth/login`) | Alta |
| B2 | Proteger rotas de escrita | Alta |
| B3 | Corrigir rotas duplicadas em `ativo.py` | Alta |
| B4 | `.env` e CORS configurável | Alta |
| B5 | Roles: `admin` (tudo) e `leitura` (só GET) | Alta |

### Frontend → 0.1.0

| # | Entrega | Prioridade |
|---|---------|------------|
| F1 | Tela de login | Alta |
| F2 | Token nas requisições | Alta |
| F3 | `VITE_API_URL` para deploy na rede | Alta |
| F4 | Ocultar escrita para perfil leitura | Alta |
| F5 | Tratar erro 401 | Média |

### Critérios de aceite → sobe MINOR para 1

- [ ] Apenas usuários logados alteram dados
- [ ] Acessível de outro PC na rede interna
- [ ] Versões visíveis e MINOR igual em front e back

---

## v0.2.0 — Fase 2: Produtividade no dia a dia

> **Leitura:** MINOR sobe para **2**.

### Backend → 0.2.0

| # | Entrega |
|---|---------|
| B6 | Busca e filtros em ativos e estoque |
| B7 | Export CSV (`/ativos/export`, `/estoque/export`) |
| B8 | Expor `alerta_reposicao` na listagem |

### Frontend → 0.2.0

| # | Entrega |
|---|---------|
| F6 | Busca e filtros nas tabelas |
| F7 | Badge de estoque baixo |
| F8 | Botão exportar CSV |
| F9 | Dashboard simples (totais + alertas) |
| F10 | Tela de histórico de estoque |

### Critérios de aceite → MINOR = 2

- [ ] Localizar máquina em < 5 segundos
- [ ] Exportar inventário em CSV
- [ ] Ver alertas de reposição na tela

---

## v0.3.0 — Fase 3: Controle ampliado

> **Leitura:** MINOR sobe para **3**.

### Backend → 0.3.0

| # | Entrega |
|---|---------|
| B9 | Tipo de equipamento (notebook, monitor, etc.) |
| B10 | Data aquisição e fim de garantia |
| B11 | Localização física |
| B12 | Histórico de alterações de ativos |

### Frontend → 0.3.0

| # | Entrega |
|---|---------|
| F11 | Select de tipo no formulário |
| F12 | Campos aquisição, garantia, local |
| F13 | Filtro por tipo |
| F14 | Timeline de histórico por ativo |

---

## v1.0.0 — Go-live (MAJOR sobe para 1)

> **Leitura:** MAJOR=**1** → produção estável · MINOR=0 · PATCH=0.

| # | Entrega |
|---|---------|
| — | 30 dias de uso interno sem perda de dados |
| — | Backup testado e documentado |
| — | Testes dos endpoints críticos |
| — | UX revisada (loading, erros, responsividade básica) |

---

## Hotfixes (só PATCH sobe)

Exemplos dentro da mesma fase:

| De | Para | Motivo |
|----|------|--------|
| 0.1.0 | 0.1.1 | Corrigir bug no login |
| 0.2.0 | 0.2.1 | CSV com encoding errado |
| 0.2.1 | 0.2.2 | Filtro quebrado |

**Não** incrementar PATCH para feature nova — isso sobe o MINOR.

---

## Fora de escopo (MINOR 4+)

- Descoberta automática na rede
- Licenças de software
- Helpdesk completo
- Active Directory
- QR Code / etiquetas

---

## Cronograma sugerido

```
Jul/2026   0.0.0   Baseline
Ago/2026   0.1.0   Fase 1 — auth + deploy
Ago/2026   0.2.0   Fase 2 — busca + export
Set/2026   0.3.0   Fase 3 — tipos + histórico
Set/2026   1.0.0   Go-live
```

---

## Registrar progresso

1. Fechar checklist da fase
2. Atualizar CHANGELOG
3. Setar versão (`0.N.0` — MINOR = número da fase)
4. Tag Git: `backend/v0.N.0` + `frontend/v0.N.0`
