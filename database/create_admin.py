import bcrypt
import mysql.connector

from app.config.settings import Settings


def create_admin() -> None:
    password = "Admin@123"

    password_hash = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt(),
    ).decode("utf-8")

    connection = mysql.connector.connect(
        host=Settings.DB_HOST,
        port=Settings.DB_PORT,
        database=Settings.DB_NAME,
        user=Settings.DB_USER,
        password=Settings.DB_PASSWORD,
    )

    cursor = connection.cursor()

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
            "Zain Ul Abideen",
            "admin",
            password_hash,
            "admin",
            True,
        ),
    )

    connection.commit()
    cursor.close()
    connection.close()

    print("Admin user created successfully.")
    print("Username: admin")
    print("Password: Admin@123")


if __name__ == "__main__":
    create_admin()