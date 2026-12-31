"""add headword_clean column: normalised, lowercase, homograph-number-free headword for matching

Revision ID: a7c3e9b5d1f2
Revises: f1a9c7d3e5b2
Create Date: 2026-12-31

"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

from linguaalayam.normalisation import clean_headword

revision: str = "a7c3e9b5d1f2"
down_revision: Union[str, None] = "f1a9c7d3e5b2"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

_BATCH_SIZE = 5000


def upgrade() -> None:
    op.add_column("dictionary_entries", sa.Column("headword_clean", sa.Text(), nullable=True))

    bind = op.get_bind()
    rows = bind.execute(sa.text("SELECT id, headword FROM dictionary_entries")).fetchall()
    for start in range(0, len(rows), _BATCH_SIZE):
        batch = rows[start : start + _BATCH_SIZE]
        params: dict[str, object] = {}
        values = []
        for i, (row_id, headword) in enumerate(batch):
            params[f"i{i}"] = row_id
            params[f"c{i}"] = clean_headword(headword)
            values.append(f"(CAST(:i{i} AS integer), CAST(:c{i} AS text))")
        bind.execute(
            sa.text(
                "UPDATE dictionary_entries AS d SET headword_clean = v.clean "
                f"FROM (VALUES {', '.join(values)}) AS v(id, clean) WHERE d.id = v.id"
            ),
            params,
        )

    op.alter_column("dictionary_entries", "headword_clean", nullable=False)
    op.create_index(
        "ix_dictionary_entries_headword_clean", "dictionary_entries", ["headword_clean"]
    )


def downgrade() -> None:
    op.drop_index("ix_dictionary_entries_headword_clean", table_name="dictionary_entries")
    op.drop_column("dictionary_entries", "headword_clean")
