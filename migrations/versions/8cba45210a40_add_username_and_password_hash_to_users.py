"""add username and password hash to users

Revision ID: 8cba45210a40
Revises: 32caba4fe1d9
Create Date: 2026-12-13 05:21:48.094796

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '8cba45210a40'
down_revision = '32caba4fe1d9'
branch_labels = None
depends_on = None


def upgrade():

    op.add_column("users",sa.Column("username", sa.String(80), nullable=True))

    op.add_column("users",sa.Column("password_hash", sa.String(255), nullable=True))

   
    op.execute("""UPDATE users SET username = LEFT(SPLIT_PART(email, '@', 1), 80), password_hash = '!'""")

    op.alter_column("users", "username", nullable=False)
    op.alter_column("users", "password_hash", nullable=False)


def downgrade():
    op.drop_column("users", "password_hash")
    op.drop_column("users", "username")