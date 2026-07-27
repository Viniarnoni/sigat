# Changelog — Frontend SIGAT

Formato: [Keep a Changelog](https://keepachangelog.com/pt-BR/1.0.0/).  
Versionamento: [docs/VERSIONAMENTO.md](../docs/VERSIONAMENTO.md)

## [Não publicado]

---

## [1.1.1] - 2026-07-27

> MAJOR=1 · MINOR=1 · PATCH=1

### Adicionado
- Status **Estoque** no formulário e filtros de ativos
- Campo **Estoque mínimo** editável no formulário de estoque
- Toasts de feedback no lugar de `alert()`
- Modal para concluir ordem de serviço (substitui `prompt()`)

### Corrigido
- Fluxo de conclusão de OS reflete status anterior do ativo (ex.: volta para Estoque)

---

## [1.1.0] - 2026-07-27

> MAJOR=1 (produção) · MINOR=1 (manutenção) · PATCH=0

### Adicionado
- Tela de Ordens de Serviço (aba Manutenção)
- Botão OS nos ativos para abrir chamado rápido
- Fluxo: Aberta → Em andamento → Concluída / Cancelada
- Card "OS Abertas" no dashboard

---

## [1.0.0] - 2026-07-27

> MAJOR=1 (produção) · MINOR=0 · PATCH=0 — go-live

### Adicionado
- Dashboard executivo com totais, alertas e garantias vencidas
- Histórico de movimentações de estoque
- Banner de erro quando a API está indisponível
- Tela inicial no Dashboard

---

## [0.3.0] - 2026-07-27

> MAJOR=0 (dev) · MINOR=3 (tipos, garantia, histórico) · PATCH=0

### Adicionado
- Select de tipo de equipamento (notebook, desktop, monitor, etc.)
- Campos de aquisição, garantia e localização
- Filtro por tipo na tabela
- Badge de garantia vencida
- Botão Histórico com timeline de alterações

---

## [0.2.0] - 2026-07-27

> MAJOR=0 (dev) · MINOR=2 (busca, export, alertas) · PATCH=0

### Adicionado
- Campo de busca em ativos e estoque
- Filtros por status e setor (ativos)
- Filtro por estoque baixo / OK (estoque)
- Badge visual "BAIXO" e destaque de linha para itens em alerta
- Contador de itens com estoque baixo
- Botão "Exportar CSV" em ambas as telas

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
