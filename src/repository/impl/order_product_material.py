from core.models import OrderProductMaterial

from ._base_sqlalchemy_repository import BaseSQLAlchemyRepository


class OrderProductMaterialRepository(BaseSQLAlchemyRepository):
    model = OrderProductMaterial
    additional_tables = ["warehouse", "material"]
