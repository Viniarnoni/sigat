# Política de versionamento — SIGAT

Backend e frontend possuem **ciclos de versão independentes**, mas seguem a **mesma regra semântica** para cada dígito.

---

## Formato

```
MAJOR . MINOR . PATCH
  │       │       └── correções dentro da fase (bugfix)
  │       └────────── fase do plano (entrega funcional)
  └────────────────── marco de produção
```

Exemplo: **`0.2.1`** = desenvolvimento interno · Fase 2 concluída · 1 correção depois.

---

## Significado de cada casa

### MAJOR — Marco de produção

| Valor | Significado |
|-------|-------------|
| `0` | Desenvolvimento / uso interno em evolução |
| `1` | **Produção estável** — go-live oficial na empresa |
| `2+` | Mudança incompatível (API quebrada, migração obrigatória) |

### MINOR — Fase do plano

| Valor | Fase | Entrega principal |
|-------|------|-------------------|
| `0` | Baseline | CRUD ativos + estoque (MVP atual) |
| `1` | Fase 1 | Login, deploy interno, correções críticas |
| `2` | Fase 2 | Busca, filtros, export CSV, alertas, dashboard |
| `3` | Fase 3 | Tipos de equipamento, garantia, histórico de ativos |
| `4+` | Expansão | Módulos futuros (manutenção, compras, etc.) |

### PATCH — Correções na fase

| Valor | Significado |
|-------|-------------|
| `0` | Release limpa da fase |
| `1`, `2`, … | Hotfix / correção sem nova funcionalidade |

**Regra:** nova funcionalidade da fase → incrementa **MINOR** e zera **PATCH**.  
Só bugfix → incrementa **PATCH**.

---

## Versão atual

| Componente | Versão | Significado |
|------------|--------|-------------|
| Backend | **0.0.0** | Dev · Baseline · Release inicial |
| Frontend | **0.0.0** | Dev · Baseline · Release inicial |

Leitura: **`0.0.0`** = ainda em desenvolvimento, fase baseline, sem patches.

---

## Roadmap de versões

| Quando | Backend | Frontend | Leitura |
|--------|---------|----------|---------|
| Agora | 0.0.0 | 0.0.0 | MVP cadastro |
| Fase 1 ok | 0.1.0 | 0.1.0 | + auth e deploy |
| Fase 2 ok | 0.2.0 | 0.2.0 | + busca e export |
| Fase 3 ok | 0.3.0 | 0.3.0 | + tipos e histórico |
| Go-live | **1.0.0** | **1.0.0** | Produção estável |
| Hotfix Fase 2 | 0.2.1 | 0.2.1 | Correção pontual |

Detalhes de cada fase: [PLANO.md](PLANO.md).

---

## Onde a versão vive

| Componente | Arquivo canônico | Exposição |
|------------|------------------|-----------|
| Backend | `backend/VERSION` | `GET /version`, `/docs`, `app.core.version` |
| Frontend | `frontend/package.json` | Header do painel, `src/config/version.ts` |

---

## Compatibilidade front ↔ back

Regra: **mesmo MAJOR.MINOR** = compatível (PATCH pode divergir levemente).

| Frontend | Backend mínimo |
|----------|----------------|
| 0.0.x | 0.0.x |
| 0.1.x | 0.1.x |
| 0.2.x | 0.2.x |
| 1.0.x | 1.0.x |

Exibição no painel:

```
SIGAT v0.0.0 · API v0.0.0
         │            │
    MINOR=0       MINOR=0  → mesma fase, OK
```

Se MINOR divergir (ex.: front `0.2.0` + back `0.1.0`), exibir aviso de incompatibilidade.

---

## Tags Git

```
backend/v0.1.0
frontend/v0.1.0
release/v0.1.0     # opcional — par testado junto
```

---

## CHANGELOG

- `backend/CHANGELOG.md`
- `frontend/CHANGELOG.md`

Ao fechar uma fase, registrar no changelog e subir **MINOR** (PATCH → 0):

```
0.0.0  →  0.1.0   (Fase 1 entregue)
0.1.0  →  0.2.0   (Fase 2 entregue)
0.3.2  →  1.0.0   (go-live; MAJOR sobe, MINOR zera)
```

---

## Processo de release

### Nova fase (ex.: Fase 1 → `0.1.0`)

1. Entregar todos os itens da fase no [PLANO.md](PLANO.md)
2. Atualizar CHANGELOG (`## [0.1.0]`)
3. Setar versão: `0.1.0` (MAJOR=0, MINOR=1, PATCH=0)
4. Tag: `backend/v0.1.0` e `frontend/v0.1.0`

### Hotfix (ex.: `0.1.0` → `0.1.1`)

1. Corrigir bug sem nova feature
2. Incrementar só **PATCH**
3. Tag: `backend/v0.1.1`

### Go-live (→ `1.0.0`)

1. Critérios de v1.0.0 do plano atendidos
2. MAJOR → `1`, MINOR → `0`, PATCH → `0`
3. Tag: `release/v1.0.0`
