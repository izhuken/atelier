from pathlib import Path

from alembic import command
from alembic.config import Config as AlembicConfig
from alembic.util import CommandError

from src.config import Config
from src.services.exc import ProcessingError


class InitDBService:
    def create_db(self) -> None:
        db_path = Path(Config.db_path)

        if not db_path.exists():
            db_path.parent.mkdir(parents=True, exist_ok=True)
            db_path.touch()

    def migrate(self) -> None:
        try:
            alembic_config = AlembicConfig()
            alembic_config.set_main_option(
                "script_location",
                str(
                    Path(__file__).parent.parent.parent
                    / "infrastructure"
                    / "migrations"
                ),
            )
            alembic_config.set_main_option("sqlalchemy.url", Config.sync_db_url)
            command.upgrade(alembic_config, "head")
        except CommandError:
            raise ProcessingError
