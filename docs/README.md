# Documentação SIGAT

| Documento | Descrição |
|-----------|-----------|
| [PLANO.md](PLANO.md) | Roadmap por fases — **MINOR = número da fase** |
| [VERSIONAMENTO.md](VERSIONAMENTO.md) | Significado de cada casa do semver |

## Esquema rápido

```
0 . N . Z
│   │   └── PATCH: hotfix
│   └────── MINOR: fase (0=baseline, 1=auth, 2=busca, 3=tipos)
└────────── MAJOR: 0=dev · 1=produção
```

## Versões atuais

| Componente | Versão | Significado |
|------------|--------|-------------|
| Backend | **0.0.0** | dev · baseline |
| Frontend | **0.0.0** | dev · baseline |

## Próxima release

**0.1.0** — Fase 1 (login + deploy). MINOR sobe de 0 → 1.
