from typing import Any

from app.repositories.user_repository import UserRepository
from app.utils.password_helper import PasswordHelper


class AuthService:
    @staticmethod
    def login(username: str, password: str) -> dict[str, Any] | None:
        username = username.strip()

        if not username or not password:
            return None

        user = UserRepository.find_by_username(username)

        if user is None:
            return None

        if not user["is_active"]:
            return None

        if not PasswordHelper.verify_password(
            password,
            user["password_hash"],
        ):
            return None

        return {
            "id": user["id"],
            "full_name": user["full_name"],
            "username": user["username"],
            "role": user["role"],
        }