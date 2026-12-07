"""Increase password hash length

Revision ID: 9b0028d7bf09
Revises: a524776a1ebb
Create Date: 2026-12-07 17:56:20.074516

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '9b0028d7bf09'
down_revision = 'a524776a1ebb'
branch_labels = None
depends_on = None


def upgrade():
    op.alter_column(
        'user',
        'password_hash',
        existing_type=sa.String(length=128),
        type_=sa.String(length=256),
        existing_nullable=True
    )


def downgrade():
    op.alter_column(
        'user',
        'password_hash',
        existing_type=sa.String(length=256),
        type_=sa.String(length=128),
        existing_nullable=True
    )