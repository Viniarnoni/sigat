# ============================================================
# SIGAT - Sistema Integrado de Gestão de Ativos de TI
# Arquivo: README_BACKEND.md
# Versão: 0.0.0  (MAJOR=dev · MINOR=baseline · PATCH=inicial)
# Propósito: Documentação técnica geral da arquitetura do Backend
# ============================================================

> Roadmap e versionamento: [docs/PLANO.md](../docs/PLANO.md) · [docs/VERSIONAMENTO.md](../docs/VERSIONAMENTO.md)

## ?? Vis?o Geral do Sistema
O SIGAT ? um ecossistema projetado para o controle centralizado de infraestrutura de TI, cobrindo o gerenciamento de colaboradores (usu?rios), invent?rio de m?quinas (ativos f?sicos) e insumos (estoque de consum?veis).

---

## ??? Arquitetura e Camadas (Camadas Isoladas)
O backend foi constru?do utilizando **FastAPI** e **SQLAlchemy**, estruturado no padr?o de responsabilidade ?nica:
- **Models (pp/models/):** Defini??o f?sica das tabelas e tipos de dados estruturados no PostgreSQL.
- **Schemas (pp/schemas/):** Contratos de entrada e sa?da validados rigorosamente via Pydantic.
- **Repositories (pp/repositories/):** Abstra??o do banco de dados baseada em um CRUD gen?rico reutiliz?vel.
- **Services (pp/services/):** Onde residem o fluxo log?stico e o cumprimento estrito das regras de neg?cio.
- **Endpoints (pp/api/v1/endpoints/):** Exposi??o dos caminhos HTTP (REST) consumidos pelo Frontend.

---

## ??? Modelo de Dados Atual (PostgreSQL + Alembic)

### 1. Tabela: usuarios
- id (Integer, PK, Serial)
- 
ome (String, Obrigat?rio)
- email (String, ?nico, Validado por formato)
- hashed_password (String, Criptografada via hashlib PBKDF2)
- 
ole (Enum: Administrador, T?cnico, Usu?rio Comum)

### 2. Tabela: tivos
- id (Integer, PK, Serial)
- patrimonio (String, ?nico, Indexado) - ex: PAT-001
- equipamento (String, Nome/Modelo da m?quina)
- status (Enum: Disponivel, Em Uso, Manutencao)
- usuario_responsavel (String, Identifica??o do portador)
- setor (String, Lota??o do ativo)

### 3. Tabela: estoque
- id (Integer, PK, Serial)
- item (String, Nome do consum?vel, ?nico) - ex: Mouse Logitech
- quantidade (Integer, Saldo atual em estoque)
- estoque_minimo (Integer, Gatilho para reposi??o)
- Propriedade calculada: lerta_reposicao (True se quantidade <= estoque_minimo)

---

## ??? Regras de Neg?cio Implementadas e Consolidadas
1. **RN01 - Unicidade de Identificadores:** O sistema barra requisi??es duplicadas para o mesmo e-mail (M?dulo Usu?rios), mesmo patrim?nio (M?dulo Ativos) e mesmo nome de consum?vel (M?dulo Estoque), devolvendo 400 Bad Request.
2. **RN02 - Seguran?a de Credenciais:** As senhas nunca s?o salvas em texto limpo. Elas passam por um processo de deriva??o com sal gerado aleatoriamente e algoritmo PBKDF2 de 100.000 itera??es.
3. **RN03 - Integridade de Estoque:** Bloqueio severo contra a inser??o de quantidades negativas no saldo de consum?veis.
