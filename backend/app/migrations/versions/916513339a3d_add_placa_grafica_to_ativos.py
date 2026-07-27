"""add_placa_grafica_to_ativos

Revision ID: 916513339a3d
Revises: 78a0ecb4c70d
Create Date: 2026-06-30 14:27:25.914678

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = '916513339a3d'
down_revision: Union[str, Sequence[str], None] = '78a0ecb4c70d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('ativos', sa.Column('processador', sa.String(), nullable=True))
    op.add_column('ativos', sa.Column('memoria_ram', sa.String(), nullable=True))
    op.add_column('ativos', sa.Column('armazenamento', sa.String(), nullable=True))
    op.add_column('ativos', sa.Column('placa_grafica', sa.String(length=150), nullable=True))
    op.add_column('ativos', sa.Column('observacoes', sa.Text(), nullable=True))
    op.alter_column('ativos', 'usuario_responsavel', existing_type=sa.VARCHAR(), nullable=True)
    op.alter_column(
        'ativos',
        'status',
        existing_type=postgresql.ENUM('DISPONIVEL', 'EM_USO', 'MANUTENCAO', name='ativostatus'),
        type_=sa.String(length=50),
        existing_nullable=False,
        postgresql_using='status::text',
    )


def downgrade() -> None:
    op.alter_column(
        'ativos',
        'status',
        existing_type=sa.String(length=50),
        type_=postgresql.ENUM('DISPONIVEL', 'EM_USO', 'MANUTENCAO', name='ativostatus'),
        existing_nullable=False,
    )
    op.alter_column('ativos', 'usuario_responsavel', existing_type=sa.VARCHAR(), nullable=False)
    op.drop_column('ativos', 'observacoes')
    op.drop_column('ativos', 'placa_grafica')
    op.drop_column('ativos', 'armazenamento')
    op.drop_column('ativos', 'memoria_ram')
    op.drop_column('ativos', 'processador')
