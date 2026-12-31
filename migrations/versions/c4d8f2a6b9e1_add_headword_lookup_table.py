"""add headword_lookup table: normalised, lowercase, homograph-number-free headword for matching

Revision ID: c4d8f2a6b9e1
Revises: f1a9c7d3e5b2
Create Date: 2026-12-31

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

from linguaalayam.normalisation import clean_headword

revision: str = "c4d8f2a6b9e1"
down_revision: str | None = "f1a9c7d3e5b2"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

_BATCH_SIZE = 5000


def upgrade() -> None:
    op.create_table(
        "headword_lookup",
        sa.Column("entry_id", sa.Integer(), nullable=False),
        sa.Column("headword_clean", sa.Text(), nullable=False),
        sa.ForeignKeyConstraint(
            ["entry_id"],
            ["dictionary_entries.id"],
            name="fk_headword_lookup_entry_id_dictionary_entries",
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("entry_id", name="pk_headword_lookup"),
    )

    bind = op.get_bind()
    rows = bind.execute(sa.text("SELECT id, headword FROM dictionary_entries")).fetchall()
    lookup = sa.table("headword_lookup", sa.column("entry_id"), sa.column("headword_clean"))
    for start in range(0, len(rows), _BATCH_SIZE):
        bind.execute(
            sa.insert(lookup),
            [
                {"entry_id": row_id, "headword_clean": clean_headword(headword)}
                for row_id, headword in rows[start : start + _BATCH_SIZE]
            ],
        )

    op.create_index("ix_headword_lookup_headword_clean", "headword_lookup", ["headword_clean"])
    op.execute("ANALYZE headword_lookup")


def downgrade() -> None:
    op.drop_index("ix_headword_lookup_headword_clean", table_name="headword_lookup")
    op.drop_table("headword_lookup")
