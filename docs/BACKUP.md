# Backup do SIGAT — PostgreSQL

Guia para preservar os dados do inventário e estoque.

---

## O que fazer backup

O PostgreSQL roda via Docker (`backend/docker-compose.yml`) com volume persistente `postgres_data`.

| Dado | Tabela |
|------|--------|
| Máquinas / ativos | `ativos`, `historico_ativos` |
| Almoxarifado | `estoque`, `historico_movimentacoes` |
| Usuários (futuro) | `usuarios` |

---

## Backup manual (recomendado semanal)

Com o container rodando:

```powershell
cd C:\sigat\backend
docker compose exec -T db pg_dump -U postgres sigat_db > backup\sigat_%date:~-4,4%%date:~-10,2%%date:~-7,2%.sql
```

Crie a pasta `backup\` antes, se não existir.

---

## Restaurar backup

```powershell
cd C:\sigat\backend
docker compose exec -T db psql -U postgres -d sigat_db < backup\sigat_YYYYMMDD.sql
```

> Atenção: isso sobrescreve dados atuais. Pare o backend antes de restaurar.

---

## Backup do volume Docker (alternativa)

Copia o volume inteiro do PostgreSQL:

```powershell
docker run --rm -v sigat_postgres_data:/data -v C:\sigat\backups:/backup alpine tar czf /backup/postgres_volume.tar.gz /data
```

Restaurar exige recriar o volume — use apenas se souber o que está fazendo.

---

## Checklist antes do go-live (1.0.0)

- [ ] Rodar `pg_dump` e abrir o arquivo `.sql` para confirmar que contém dados
- [ ] Guardar backup fora do PC (nuvem ou HD externo)
- [ ] Anotar versão do SIGAT no momento do backup (`GET /version`)

---

## Frequência sugerida

| Cenário | Frequência |
|---------|------------|
| Uso diário na empresa | Semanal |
| Após cadastros em massa | Imediato |
| Antes de atualizar versão | Obrigatório |
