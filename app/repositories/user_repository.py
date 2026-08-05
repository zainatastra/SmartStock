from typing import Any

from app.config.database import Database


class UserRepository:
    @staticmethod
    def find_by_username(username: str) -> dict[str, Any] | None:
        connection = Database.get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            cursor.execute(
                """
                SELECT
                    id,
                    full_name,
                    username,
                    password_hash,
                    role,
                    is_active
                FROM users
                WHERE username = %s
                LIMIT 1
                """,
                (username,),
            )

            return cursor.fetchone()

        finally:
            cursor.close()
            connection.close()