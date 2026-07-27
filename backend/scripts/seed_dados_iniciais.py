"""Popula o banco com dados de exemplo para uso local."""
from datetime import date

from app.core.database import SessionLocal
from app.models.ativo import Ativo
from app.models.estoque import Estoque


ATIVOS = [
    {
        "patrimonio": "PAT-202401-001",
        "tipo": "NOTEBOOK",
        "equipamento": "Dell Latitude 5540",
        "usuario_responsavel": "Vinícius",
        "setor": "TI",
        "localizacao": "Sala TI - Mesa 1",
        "status": "EM_USO",
        "data_aquisicao": date(2024, 3, 15),
        "data_garantia": date(2027, 3, 15),
        "processador": "Intel Core i7-1365U",
        "memoria_ram": "16 GB",
        "armazenamento": "512 GB SSD",
        "placa_grafica": "Intel Iris Xe",
    },
    {
        "patrimonio": "PAT-202402-014",
        "tipo": "DESKTOP",
        "equipamento": "Lenovo ThinkCentre M70q",
        "usuario_responsavel": "Financeiro",
        "setor": "Administrativo",
        "localizacao": "Financeiro - Posição 3",
        "status": "EM_USO",
        "data_aquisicao": date(2024, 5, 10),
        "data_garantia": date(2026, 5, 10),
        "processador": "Intel Core i5-12400",
        "memoria_ram": "8 GB",
        "armazenamento": "256 GB SSD",
    },
    {
        "patrimonio": "PAT-202310-088",
        "tipo": "MONITOR",
        "equipamento": "LG 27UL500-W",
        "usuario_responsavel": "Vinícius",
        "setor": "TI",
        "localizacao": "Sala TI - Mesa 1",
        "status": "EM_USO",
        "data_aquisicao": date(2023, 10, 2),
        "data_garantia": date(2025, 10, 2),
    },
    {
        "patrimonio": "PAT-202206-042",
        "tipo": "NOTEBOOK",
        "equipamento": "HP ProBook 450 G8",
        "usuario_responsavel": "Comercial",
        "setor": "Vendas",
        "localizacao": "Comercial - Home office",
        "status": "EM_USO",
        "data_aquisicao": date(2022, 6, 20),
        "data_garantia": date(2024, 6, 20),
        "processador": "Intel Core i5-1135G7",
        "memoria_ram": "8 GB",
        "armazenamento": "256 GB SSD",
        "observacoes": "Garantia vencida — avaliar substituição",
    },
    {
        "patrimonio": "PAT-202501-003",
        "tipo": "IMPRESSORA",
        "equipamento": "HP LaserJet Pro M404dn",
        "setor": "Administrativo",
        "localizacao": "Copa / Recepção",
        "status": "EM_USO",
        "data_aquisicao": date(2025, 1, 8),
        "data_garantia": date(2026, 1, 8),
    },
    {
        "patrimonio": "PAT-202003-120",
        "tipo": "DESKTOP",
        "equipamento": "Dell OptiPlex 3070",
        "setor": "TI",
        "localizacao": "Almoxarifado TI",
        "status": "ESTOQUE",
        "data_aquisicao": date(2020, 3, 1),
        "data_garantia": date(2023, 3, 1),
        "processador": "Intel Core i5-9500",
        "memoria_ram": "8 GB",
        "armazenamento": "500 GB HDD",
        "observacoes": "Reserva para substituição emergencial",
    },
]

ESTOQUE = [
    {"item": "Cabo HDMI 2m", "quantidade": 12, "estoque_minimo": 5, "descricao": "Cabo HDMI padrão para monitores"},
    {"item": "Mouse USB", "quantidade": 3, "estoque_minimo": 5, "descricao": "Mouse óptico básico"},
    {"item": "Teclado ABNT2", "quantidade": 8, "estoque_minimo": 4, "descricao": "Teclado com fio USB"},
    {"item": "SSD 256 GB SATA", "quantidade": 2, "estoque_minimo": 3, "descricao": "Upgrade de armazenamento"},
    {"item": "Memória RAM 8 GB DDR4", "quantidade": 4, "estoque_minimo": 2, "descricao": "SODIMM 2666 MHz"},
    {"item": "Fonte notebook Dell 65W", "quantidade": 1, "estoque_minimo": 2, "descricao": "Carregador reserva Latitude"},
]


def seed() -> None:
    db = SessionLocal()
    try:
        if db.query(Ativo).count() > 0 or db.query(Estoque).count() > 0:
            print("Banco já possui dados — seed ignorado.")
            return

        for dados in ATIVOS:
            db.add(Ativo(**dados))
        for dados in ESTOQUE:
            db.add(Estoque(**dados))
        db.commit()
        print(f"Seed concluído: {len(ATIVOS)} ativos e {len(ESTOQUE)} itens de estoque.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
