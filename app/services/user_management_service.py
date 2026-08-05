from mysql.connector import IntegrityError

from app.models.user import User
from app.repositories.user_management_repository import (
    UserManagementRepository,
)
from app.utils.password_helper import PasswordHelper


class UserManagementService:
    VALID_ROLES = {
        "admin",
        "cashier",
    }

    @staticmethod
    def get_all() -> list[dict]:
        return UserManagementRepository.get_all()

    @staticmethod
    def create(
        full_name: str,
        username: str,
        password: str,
        confirm_password: str,
        role: str,
        is_active: bool = True,
    ) -> int:
        clean_full_name = full_name.strip()
        clean_username = username.strip().lower()
        clean_role = role.strip().lower()

        UserManagementService._validate_user_details(
            full_name=clean_full_name,
            username=clean_username,
            role=clean_role,
        )

        UserManagementService._validate_password(
            password=password,
            confirm_password=confirm_password,
        )

        user = User(
            id=None,
            full_name=clean_full_name,
            username=clean_username,
            password_hash=PasswordHelper.hash_password(
                password
            ),
            role=clean_role,
            is_active=is_active,
        )

        try:
            return UserManagementRepository.create(user)

        except IntegrityError as error:
            if error.errno == 1062:
                raise ValueError(
                    "A user with this username already exists."
                ) from error

            raise

    @staticmethod
    def update(
        user_id: int,
        current_user_id: int,
        full_name: str,
        username: str,
        role: str,
        is_active: bool,
    ) -> bool:
        if user_id <= 0:
            raise ValueError(
                "A valid user must be selected."
            )

        clean_full_name = full_name.strip()
        clean_username = username.strip().lower()
        clean_role = role.strip().lower()

        UserManagementService._validate_user_details(
            full_name=clean_full_name,
            username=clean_username,
            role=clean_role,
        )

        if user_id == current_user_id and not is_active:
            raise ValueError(
                "You cannot deactivate your own account."
            )

        user = User(
            id=user_id,
            full_name=clean_full_name,
            username=clean_username,
            password_hash="",
            role=clean_role,
            is_active=is_active,
        )

        try:
            return UserManagementRepository.update(user)

        except IntegrityError as error:
            if error.errno == 1062:
                raise ValueError(
                    "A user with this username already exists."
                ) from error

            raise

    @staticmethod
    def update_password(
        user_id: int,
        password: str,
        confirm_password: str,
    ) -> bool:
        if user_id <= 0:
            raise ValueError(
                "A valid user must be selected."
            )

        UserManagementService._validate_password(
            password=password,
            confirm_password=confirm_password,
        )

        password_hash = PasswordHelper.hash_password(
            password
        )

        return UserManagementRepository.update_password(
            user_id=user_id,
            password_hash=password_hash,
        )

    @staticmethod
    def delete(
        user_id: int,
        current_user_id: int,
    ) -> bool:
        if user_id <= 0:
            raise ValueError(
                "A valid user must be selected."
            )

        if user_id == current_user_id:
            raise ValueError(
                "You cannot delete your own account."
            )

        try:
            return UserManagementRepository.delete(
                user_id
            )

        except IntegrityError as error:
            if error.errno == 1451:
                raise ValueError(
                    "This user cannot be deleted because system "
                    "records are linked to the account. "
                    "Deactivate it instead."
                ) from error

            raise

    @staticmethod
    def _validate_user_details(
        full_name: str,
        username: str,
        role: str,
    ) -> None:
        if not full_name:
            raise ValueError(
                "Full name is required."
            )

        if len(full_name) > 100:
            raise ValueError(
                "Full name cannot exceed 100 characters."
            )

        if not username:
            raise ValueError(
                "Username is required."
            )

        if len(username) > 50:
            raise ValueError(
                "Username cannot exceed 50 characters."
            )

        if " " in username:
            raise ValueError(
                "Username cannot contain spaces."
            )

        if role not in UserManagementService.VALID_ROLES:
            raise ValueError(
                "Please select a valid role."
            )

    @staticmethod
    def _validate_password(
        password: str,
        confirm_password: str,
    ) -> None:
        if not password:
            raise ValueError(
                "Password is required."
            )

        if len(password) < 8:
            raise ValueError(
                "Password must contain at least 8 characters."
            )

        if password != confirm_password:
            raise ValueError(
                "Password and confirmation do not match."
            )