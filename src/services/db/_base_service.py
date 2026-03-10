from typing import TypeVar

from src.repository.impl import BaseSQLAlchemyRepository

from ._base_create_service import BaseCreateService
from ._base_delete_service import BaseDeleteService
from ._base_update_service import BaseUpdateService
from ._read_only_service import BaseReadOnlyService

T = TypeVar("T")


class BaseService(
    BaseReadOnlyService, BaseCreateService, BaseUpdateService, BaseDeleteService
):
    _repository: BaseSQLAlchemyRepository
