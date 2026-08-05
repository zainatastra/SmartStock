from typing import Any

from app.config.database import Database
from app.models.category import Category


class CategoryRepository:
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
                    description,
                    created_at,
                    updated_at
                FROM categories
                ORDER BY name ASC
                """
            )

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def create(category: Category) -> int:
        connection = Database.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                INSERT INTO categories (
                    name,
                    description
                )
                VALUES (%s, %s)
                """,
                (
                    category.name,
                    category.description,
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
    def update(category: Category) -> bool:
        if category.id is None:
            raise ValueError("Category ID is required for update.")

        connection = Database.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                UPDATE categories
                SET
                    name = %s,
                    description = %s
                WHERE id = %s
                """,
                (
                    category.name,
                    category.description,
                    category.id,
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
    def delete(category_id: int) -> bool:
        connection = Database.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                DELETE FROM categories
                WHERE id = %s
                """,
                (category_id,),
            )

            connection.commit()
            return cursor.rowcount > 0

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()