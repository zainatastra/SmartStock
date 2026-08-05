import re

from mysql.connector import IntegrityError

from app.models.customer import Customer
from app.repositories.customer_repository import CustomerRepository


class CustomerService:
    EMAIL_PATTERN = re.compile(
        r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    )

    @staticmethod
    def get_all() -> list[dict]:
        return CustomerRepository.get_all()

    @staticmethod
    def create(
        name: str,
        phone: str,
        email: str,
        address: str,
        is_active: bool = True,
    ) -> int:
        customer = CustomerService._build_customer(
            customer_id=None,
            name=name,
            phone=phone,
            email=email,
            address=address,
            is_active=is_active,
        )

        try:
            return CustomerRepository.create(customer)

        except IntegrityError as error:
            if error.errno == 1062:
                raise ValueError(
                    "A customer with these details already exists."
                ) from error
            raise

    @staticmethod
    def update(
        customer_id: int,
        name: str,
        phone: str,
        email: str,
        address: str,
        is_active: bool,
    ) -> bool:
        if customer_id <= 0:
            raise ValueError("A valid customer must be selected.")

        customer = CustomerService._build_customer(
            customer_id=customer_id,
            name=name,
            phone=phone,
            email=email,
            address=address,
            is_active=is_active,
        )

        try:
            return CustomerRepository.update(customer)

        except IntegrityError as error:
            if error.errno == 1062:
                raise ValueError(
                    "A customer with these details already exists."
                ) from error
            raise

    @staticmethod
    def delete(customer_id: int) -> bool:
        if customer_id <= 0:
            raise ValueError("A valid customer must be selected.")

        try:
            return CustomerRepository.delete(customer_id)

        except IntegrityError as error:
            if error.errno == 1451:
                raise ValueError(
                    "This customer cannot be deleted because sales "
                    "records are linked to it."
                ) from error
            raise

    @staticmethod
    def _build_customer(
        customer_id: int | None,
        name: str,
        phone: str,
        email: str,
        address: str,
        is_active: bool,
    ) -> Customer:
        clean_name = name.strip()
        clean_phone = phone.strip() or None
        clean_email = email.strip() or None
        clean_address = address.strip() or None

        if not clean_name:
            raise ValueError("Customer name is required.")

        if len(clean_name) > 150:
            raise ValueError(
                "Customer name cannot exceed 150 characters."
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

            if not CustomerService.EMAIL_PATTERN.match(clean_email):
                raise ValueError(
                    "Please enter a valid email address."
                )

        return Customer(
            id=customer_id,
            name=clean_name,
            phone=clean_phone,
            email=clean_email,
            address=clean_address,
            is_active=is_active,
        )