from typing import Any

from app.config.database import Database
from app.models.user import User


class UserManagementRepository:
    @staticmethod
    def get_all() -> list[dict[str, Any]]:
        connection = Database.get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            cursor.execute(
                """
                SELECT
                    id,
                    full_name,
                    username,
                    role,
                    is_active,
                    created_at,
                    updated_at
                FROM users
                ORDER BY full_name ASC
                """
            )

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def create(user: User) -> int:
        connection = Database.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                INSERT INTO users (
                    full_name,
                    username,
                    password_hash,
                    role,
                    is_active
                )
                VALUES (%s, %s, %s, %s, %s)
                """,
                (
                    user.full_name,
                    user.username,
                    user.password_hash,
                    user.role,
                    user.is_active,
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
    def update(user: User) -> bool:
        if user.id is None:
            raise ValueError("User ID is required for update.")

        connection = Database.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                UPDATE users
                SET
                    full_name = %s,
                    username = %s,
                    role = %s,
                    is_active = %s
                WHERE id = %s
                """,
                (
                    user.full_name,
                    user.username,
                    user.role,
                    user.is_active,
                    user.id,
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
    def update_password(
        user_id: int,
        password_hash: str,
    ) -> bool:
        connection = Database.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                UPDATE users
                SET password_hash = %s
                WHERE id = %s
                """,
                (
                    password_hash,
                    user_id,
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
    def delete(user_id: int) -> bool:
        connection = Database.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                DELETE FROM users
                WHERE id = %s
                """,
                (user_id,),
            )

            connection.commit()
            return cursor.rowcount > 0

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()