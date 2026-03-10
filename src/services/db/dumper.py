from datetime import datetime
from sqlite3 import Error, connect
from uuid import UUID

from src.config import Config


class SQLiteDumper:
    def dumps_db(self, backup_folder) -> None:
        con = connect(Config.db_path)
        bck = connect(
            f"{backup_folder}/backup-{datetime.now().strftime('%Y-%m-%d_%H-%M')}.db"
        )

        with bck:
            con.backup(bck, pages=1)

        bck.close()
        con.close()

    def restore_database(self, path: str):
        try:
            source_conn = connect(path)

            with connect(Config.db_path) as destination_conn:
                source_conn.backup(destination_conn)

        except Error:
            pass
        finally:
            if source_conn:
                source_conn.close()

    def export_for_contractor(
        self,
        export_folder: str,
        warehouse_id: UUID,
        contractor_id: UUID,
        order_id: UUID,
        user_id: UUID,
    ):
        backup_file_name = (
            f"{export_folder}/export-{datetime.now().strftime('%Y-%m-%d_%H-%M')}.db"
        )
        con = connect(Config.db_path)
        bck = connect(backup_file_name)

        with bck:
            con.backup(bck, pages=1)

        bck.close()
        con.close()

        bck = connect(backup_file_name)
        bck.cursor()
        bck.execute(
            'DELETE FROM "contractor" WHERE id != ?',
            (self.__uuid_to_sql_format(contractor_id),),
        )

        bck.execute(
            'DELETE FROM "order_product" WHERE order_id != ?',
            (self.__uuid_to_sql_format(order_id),),
        )
        bck.execute('DELETE FROM "invoice_snapshot"')
        bck.execute('DELETE FROM "invoice"')

        bck.execute(
            'DELETE FROM "storage" WHERE warehouse_id != ?',
            (self.__uuid_to_sql_format(warehouse_id),),
        )
        bck.execute(
            'DELETE FROM "warehouse" WHERE id != ?',
            (self.__uuid_to_sql_format(warehouse_id),),
        )

        bck.execute(
            'UPDATE "order" set client_id = ? WHERE id = ?',
            (None, self.__uuid_to_sql_format(order_id)),
        )
        bck.execute(
            'DELETE FROM "order" WHERE id != ?',
            (self.__uuid_to_sql_format(order_id),),
        )
        bck.execute('DELETE FROM "client"')

        bck.execute(
            'UPDATE "user" set status = ? WHERE id = ?',
            ("ACTIVE", self.__uuid_to_sql_format(user_id)),
        )
        bck.execute(
            'DELETE FROM "user" WHERE id != ?',
            (self.__uuid_to_sql_format(user_id),),
        )
        bck.commit()
        bck.close()

    def __uuid_to_sql_format(self, uuid: UUID) -> str:
        return str(uuid).replace("-", "")
