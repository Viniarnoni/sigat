# Changelog — Frontend SIGAT

Formato: [Keep a Changelog](https://keepachangelog.com/pt-BR/1.0.0/).  
Versionamento: [docs/VERSIONAMENTO.md](../docs/VERSIONAMENTO.md)

## [Não publicado]

### Planejado (0.1.0 — Fase 1, MINOR=1)
- Tela de login e persistência de token
- URL da API via `VITE_API_URL`
- Controle de permissões por perfil

---

## [0.0.0] - 2026-07-27

> MAJOR=0 (dev) · MINOR=0 (baseline) · PATCH=0 (release inicial)

### Adicionado
- Painel com sidebar e navegação entre módulos
- Tela de inventário de máquinas (CRUD)
- Tela de almoxarifado / consumíveis (CRUD + ajuste de quantidade)
- Exibição de versão frontend + backend no header
- URL da API centralizada em `src/config/version.ts`
- UI dark mode com ícones Lucide React

### Limitações conhecidas
- Sem autenticação
- Sem busca, filtros ou exportação
