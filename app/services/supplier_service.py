import re

from mysql.connector import IntegrityError

from app.models.supplier import Supplier
from app.repositories.supplier_repository import SupplierRepository


class SupplierService:
    EMAIL_PATTERN = re.compile(
        r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    )

    @staticmethod
    def get_all() -> list[dict]:
        return SupplierRepository.get_all()

    @staticmethod
    def create(
        name: str,
        contact_person: str,
        phone: str,
        email: str,
        address: str,
        is_active: bool = True,
    ) -> int:
        supplier = SupplierService._build_supplier(
            supplier_id=None,
            name=name,
            contact_person=contact_person,
            phone=phone,
            email=email,
            address=address,
            is_active=is_active,
        )

        try:
            return SupplierRepository.create(supplier)

        except IntegrityError as error:
            if error.errno == 1062:
                raise ValueError(
                    "A supplier with these details already exists."
                ) from error
            raise

    @staticmethod
    def update(
        supplier_id: int,
        name: str,
        contact_person: str,
        phone: str,
        email: str,
        address: str,
        is_active: bool,
    ) -> bool:
        if supplier_id <= 0:
            raise ValueError("A valid supplier must be selected.")

        supplier = SupplierService._build_supplier(
            supplier_id=supplier_id,
            name=name,
            contact_person=contact_person,
            phone=phone,
            email=email,
            address=address,
            is_active=is_active,
        )

        try:
            return SupplierRepository.update(supplier)

        except IntegrityError as error:
            if error.errno == 1062:
                raise ValueError(
                    "A supplier with these details already exists."
                ) from error
            raise

    @staticmethod
    def delete(supplier_id: int) -> bool:
        if supplier_id <= 0:
            raise ValueError("A valid supplier must be selected.")

        try:
            return SupplierRepository.delete(supplier_id)

        except IntegrityError as error:
            if error.errno == 1451:
                raise ValueError(
                    "This supplier cannot be deleted because products "
                    "or stock records are linked to it."
                ) from error
            raise

    @staticmethod
    def _build_supplier(
        supplier_id: int | None,
        name: str,
        contact_person: str,
        phone: str,
        email: str,
        address: str,
        is_active: bool,
    ) -> Supplier:
        clean_name = name.strip()
        clean_contact_person = contact_person.strip() or None
        clean_phone = phone.strip() or None
        clean_email = email.strip() or None
        clean_address = address.strip() or None

        if not clean_name:
            raise ValueError("Supplier name is required.")

        if len(clean_name) > 150:
            raise ValueError(
                "Supplier name cannot exceed 150 characters."
            )

        if clean_contact_person and len(clean_contact_person) > 150:
            raise ValueError(
                "Contact person cannot exceed 150 characters."
            )

        if clean_phone and len(clean_phone) > 30:
            raise ValueError(
                "Phone number cannot exceed 30 characters."
            )

        if clean_email:
            if len(clean_email) > 150:
                raise ValueError(
                    "Email cannot exceed 150 characters."
                )

            if not SupplierService.EMAIL_PATTERN.match(clean_email):
                raise ValueError(
                    "Please enter a valid email address."
                )

        return Supplier(
            id=supplier_id,
            name=clean_name,
            contact_person=clean_contact_person,
            phone=clean_phone,
            email=clean_email,
            address=clean_address,
            is_active=is_active,
        )