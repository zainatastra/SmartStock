from typing import Any

from app.config.database import Database
from app.models.supplier import Supplier


class SupplierRepository:
    @staticmethod
    def get_all() -> list[dict[str, Any]]:
        connection = Database.get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            cursor.execute(
                """
                SELECT
                    id,
                    name,
                    contact_person,
                    phone,
                    email,
                    address,
                    is_active,
                    created_at,
                    updated_at
                FROM suppliers
                ORDER BY name ASC
                """
            )

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def create(supplier: Supplier) -> int:
        connection = Database.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                INSERT INTO suppliers (
                    name,
                    contact_person,
                    phone,
                    email,
                    address,
                    is_active
                )
                VALUES (%s, %s, %s, %s, %s, %s)
                """,
                (
                    supplier.name,
                    supplier.contact_person,
                    supplier.phone,
                    supplier.email,
                    supplier.address,
                    supplier.is_active,
                ),
            )

            connection.commit()
            return cursor.lastrowid

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def update(supplier: Supplier) -> bool:
        if supplier.id is None:
            raise ValueError("Supplier ID is required for update.")

        connection = Database.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                UPDATE suppliers
                SET
                    name = %s,
                    contact_person = %s,
                    phone = %s,
                    email = %s,
                    address = %s,
                    is_active = %s
                WHERE id = %s
                """,
                (
                    supplier.name,
                    supplier.contact_person,
                    supplier.phone,
                    supplier.email,
                    supplier.address,
                    supplier.is_active,
                    supplier.id,
                ),
            )

            connection.commit()
            return cursor.rowcount > 0

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def delete(supplier_id: int) -> bool:
        connection = Database.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                DELETE FROM suppliers
                WHERE id = %s
                """,
                (supplier_id,),
            )

            connection.commit()
            return cursor.rowcount > 0

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()