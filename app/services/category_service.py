from mysql.connector import IntegrityError

from app.models.category import Category
from app.repositories.category_repository import CategoryRepository


class CategoryService:
    @staticmethod
    def get_all() -> list[dict]:
        return CategoryRepository.get_all()

    @staticmethod
    def create(name: str, description: str) -> int:
        clean_name = name.strip()
        clean_description = description.strip() or None

        if not clean_name:
            raise ValueError("Category name is required.")

        if len(clean_name) > 100:
            raise ValueError("Category name cannot exceed 100 characters.")

        try:
            category = Category(
                id=None,
                name=clean_name,
                description=clean_description,
            )

            return CategoryRepository.create(category)

        except IntegrityError as error:
            if error.errno == 1062:
                raise ValueError(
                    "A category with this name already exists."
                ) from error

            raise

    @staticmethod
    def update(
        category_id: int,
        name: str,
        description: str,
    ) -> bool:
        clean_name = name.strip()
        clean_description = description.strip() or None

        if category_id <= 0:
            raise ValueError("A valid category must be selected.")

        if not clean_name:
            raise ValueError("Category name is required.")

        if len(clean_name) > 100:
            raise ValueError("Category name cannot exceed 100 characters.")

        try:
            category = Category(
                id=category_id,
                name=clean_name,
                description=clean_description,
            )

            return CategoryRepository.update(category)

        except IntegrityError as error:
            if error.errno == 1062:
                raise ValueError(
                    "A category with this name already exists."
                ) from error

            raise

    @staticmethod
    def delete(category_id: int) -> bool:
        if category_id <= 0:
            raise ValueError("A valid category must be selected.")

        try:
            return CategoryRepository.delete(category_id)

        except IntegrityError as error:
            if error.errno == 1451:
                raise ValueError(
                    "This category cannot be deleted because products are assigned to it."
                ) from error

            raise