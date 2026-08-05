from typing import Any

from app.config.database import Database
from app.models.customer import Customer


class CustomerRepository:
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
                    phone,
                    email,
                    address,
                    is_active,
                    created_at,
                    updated_at
                FROM customers
                ORDER BY name ASC
                """
            )

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def create(customer: Customer) -> int:
        connection = Database.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                INSERT INTO customers (
                    name,
                    phone,
                    email,
                    address,
                    is_active
                )
                VALUES (%s, %s, %s, %s, %s)
                """,
                (
                    customer.name,
                    customer.phone,
                    customer.email,
                    customer.address,
                    customer.is_active,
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
    def update(customer: Customer) -> bool:
        if customer.id is None:
            raise ValueError("Customer ID is required for update.")

        connection = Database.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                UPDATE customers
                SET
                    name = %s,
                    phone = %s,
                    email = %s,
                    address = %s,
                    is_active = %s
                WHERE id = %s
                """,
                (
                    customer.name,
                    customer.phone,
                    customer.email,
                    customer.address,
                    customer.is_active,
                    customer.id,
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
    def delete(customer_id: int) -> bool:
        connection = Database.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                DELETE FROM customers
                WHERE id = %s
                """,
                (customer_id,),
            )

            connection.commit()
            return cursor.rowcount > 0

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()