"""fixture

Revision ID: e258836739dc
Revises: c163d0784497
Create Date: 2026-05-02 05:42:17.232092

"""

from typing import Sequence, Union
from uuid import uuid4

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "e258836739dc"
down_revision: Union[str, None] = "c163d0784497"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def generate_sqlite_uuid():
    return str(uuid4()).replace("-", "")


MATERIALS = [
    {"id": generate_sqlite_uuid(), "name": "Метр", "code": "006"},
    {"id": generate_sqlite_uuid(), "name": "Килограмм", "code": "166"},
    {"id": generate_sqlite_uuid(), "name": "Штука", "code": "796"},
]

SIZES = [
    {"id": generate_sqlite_uuid(), "value": "40", "height": "170-176"},
    {"id": generate_sqlite_uuid(), "value": "44", "height": "170-176"},
    {"id": generate_sqlite_uuid(), "value": "46", "height": "170-176"},
    {"id": generate_sqlite_uuid(), "value": "48", "height": "176-182"},
    {"id": generate_sqlite_uuid(), "value": "50", "height": "176-182"},
    {"id": generate_sqlite_uuid(), "value": "52", "height": "176-182"},
    {"id": generate_sqlite_uuid(), "value": "54", "height": "176-182"},
    {"id": generate_sqlite_uuid(), "value": "56-58", "height": "182-188"},
    {"id": generate_sqlite_uuid(), "value": "60-62", "height": "182-188"},
]


admin = {
    "id": generate_sqlite_uuid(),
    "username": "gAAAAABp9WZ4Pq1FSfFNFsw-y8FrnglT-LepOAO7vWy0hLVnGbOChUPnzA6RlQcqA9ECb6iTKX3W0EJFhk8TcIZoWu1HO9jb2dQUZZKXkLD9rXQxG1Mxv7Y=",
    "password": "c55e631de116520a724003c105071900ee6da8509691edc904816b589ee2d0bd",
}


def upgrade() -> None:
    op.execute(
        f'insert into user (id, username, password, status) values ("{admin["id"]}", "{admin["username"]}", "{admin["password"]}", "ACTIVE")'
    )

    for material in MATERIALS:
        op.execute(
            f'insert into material_metric (id, name, code) values ("{material["id"]}", "{material["name"]}", "{material["code"]}")'
        )

    for size in SIZES:
        op.execute(
            f'insert into product_size (id, value, height) values ("{size["id"]}", "{size["value"]}", "{size["height"]}")'
        )
    # ### end Alembic commands ###


def downgrade() -> None:
    for material in MATERIALS:
        op.execute(f'delete from material_metric where id = "{material["id"]}"')

    for size in SIZES:
        op.execute(f'delete from product_size where id = "{size["id"]}"')

    op.execute(f'delete from user where id = "{admin["id"]}"')

    pass
    # ### end Alembic commands ###
