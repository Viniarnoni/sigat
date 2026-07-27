"""criar ordens servico v1.1.0

Revision ID: c3d4e5f6a7b8
Revises: b2c3d4e5f6a7
Create Date: 2026-07-27 10:05:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "c3d4e5f6a7b8"
down_revision: Union[str, Sequence[str], None] = "b2c3d4e5f6a7"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "ordens_servico",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("ativo_id", sa.Integer(), nullable=False),
        sa.Column("titulo", sa.String(), nullable=False),
        sa.Column("descricao", sa.Text(), nullable=True),
        sa.Column("status", sa.String(), nullable=False),
        sa.Column("prioridade", sa.String(), nullable=False),
        sa.Column("responsavel", sa.String(), nullable=True),
        sa.Column("solucao", sa.Text(), nullable=True),
        sa.Column("data_abertura", sa.DateTime(), nullable=False),
        sa.Column("data_conclusao", sa.DateTime(), nullable=True),
        sa.ForeignKeyConstraint(["ativo_id"], ["ativos.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_ordens_servico_id"), "ordens_servico", ["id"], unique=False)


def downgrade() -> None:
    op.drop_index(op.f("ix_ordens_servico_id"), table_name="ordens_servico")
    op.drop_table("ordens_servico")
