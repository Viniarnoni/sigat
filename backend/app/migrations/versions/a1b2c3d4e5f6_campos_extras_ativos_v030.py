"""campos extras ativos v0.3.0

Revision ID: a1b2c3d4e5f6
Revises: 916513339a3d
Create Date: 2026-07-27 09:20:00.000000

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "a1b2c3d4e5f6"
down_revision: Union[str, Sequence[str], None] = "916513339a3d"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("ativos", sa.Column("tipo", sa.String(), nullable=False, server_default="NOTEBOOK"))
    op.add_column("ativos", sa.Column("localizacao", sa.String(), nullable=True))
    op.add_column("ativos", sa.Column("data_aquisicao", sa.Date(), nullable=True))
    op.add_column("ativos", sa.Column("data_garantia", sa.Date(), nullable=True))

    op.create_table(
        "historico_ativos",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("ativo_id", sa.Integer(), nullable=False),
        sa.Column("campo", sa.String(), nullable=False),
        sa.Column("valor_anterior", sa.String(), nullable=True),
        sa.Column("valor_novo", sa.String(), nullable=True),
        sa.Column("data_alteracao", sa.DateTime(), nullable=True),
        sa.ForeignKeyConstraint(["ativo_id"], ["ativos.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_historico_ativos_id"), "historico_ativos", ["id"], unique=False)


def downgrade() -> None:
    op.drop_index(op.f("ix_historico_ativos_id"), table_name="historico_ativos")
    op.drop_table("historico_ativos")
    op.drop_column("ativos", "data_garantia")
    op.drop_column("ativos", "data_aquisicao")
    op.drop_column("ativos", "localizacao")
    op.drop_column("ativos", "tipo")
