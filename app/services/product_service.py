from decimal import Decimal, InvalidOperation

from mysql.connector import IntegrityError

from app.models.product import Product
from app.repositories.product_repository import ProductRepository


class ProductService:
    @staticmethod
    def get_all() -> list[dict]:
        return ProductRepository.get_all()

    @staticmethod
    def create(
        category_id: int,
        supplier_id: int | None,
        name: str,
        sku: str,
        description: str,
        purchase_price: str,
        sale_price: str,
        quantity: str,
        reorder_level: str,
        is_active: bool = True,
    ) -> int:
        product = ProductService._build_product(
            product_id=None,
            category_id=category_id,
            supplier_id=supplier_id,
            name=name,
            sku=sku,
            description=description,
            purchase_price=purchase_price,
            sale_price=sale_price,
            quantity=quantity,
            reorder_level=reorder_level,
            is_active=is_active,
        )

        try:
            return ProductRepository.create(product)

        except IntegrityError as error:
            if error.errno == 1062:
                raise ValueError(
                    "A product with this SKU already exists."
                ) from error
            raise

    @staticmethod
    def update(
        product_id: int,
        category_id: int,
        supplier_id: int | None,
        name: str,
        sku: str,
        description: str,
        purchase_price: str,
        sale_price: str,
        quantity: str,
        reorder_level: str,
        is_active: bool,
    ) -> bool:
        if product_id <= 0:
            raise ValueError("A valid product must be selected.")

        product = ProductService._build_product(
            product_id=product_id,
            category_id=category_id,
            supplier_id=supplier_id,
            name=name,
            sku=sku,
            description=description,
            purchase_price=purchase_price,
            sale_price=sale_price,
            quantity=quantity,
            reorder_level=reorder_level,
            is_active=is_active,
        )

        try:
            return ProductRepository.update(product)

        except IntegrityError as error:
            if error.errno == 1062:
                raise ValueError(
                    "A product with this SKU already exists."
                ) from error
            raise

    @staticmethod
    def delete(product_id: int) -> bool:
        if product_id <= 0:
            raise ValueError("A valid product must be selected.")

        try:
            return ProductRepository.delete(product_id)

        except IntegrityError as error:
            if error.errno == 1451:
                raise ValueError(
                    "This product cannot be deleted because stock or "
                    "sales records are linked to it."
                ) from error
            raise

    @staticmethod
    def _build_product(
        product_id: int | None,
        category_id: int,
        supplier_id: int | None,
        name: str,
        sku: str,
        description: str,
        purchase_price: str,
        sale_price: str,
        quantity: str,
        reorder_level: str,
        is_active: bool,
    ) -> Product:
        clean_name = name.strip()
        clean_sku = sku.strip().upper()
        clean_description = description.strip() or None

        if category_id <= 0:
            raise ValueError("Please select a category.")

        if supplier_id is not None and supplier_id <= 0:
            raise ValueError("Please select a valid supplier.")

        if not clean_name:
            raise ValueError("Product name is required.")

        if len(clean_name) > 150:
            raise ValueError(
                "Product name cannot exceed 150 characters."
            )

        if not clean_sku:
            raise ValueError("Product SKU is required.")

        if len(clean_sku) > 100:
            raise ValueError(
                "Product SKU cannot exceed 100 characters."
            )

        try:
            clean_purchase_price = Decimal(
                purchase_price.strip()
            )
            clean_sale_price = Decimal(
                sale_price.strip()
            )
        except InvalidOperation as error:
            raise ValueError(
                "Purchase price and sale price must be valid numbers."
            ) from error

        if clean_purchase_price < 0:
            raise ValueError(
                "Purchase price cannot be negative."
            )

        if clean_sale_price < 0:
            raise ValueError(
                "Sale price cannot be negative."
            )

        try:
            clean_quantity = int(quantity.strip())
            clean_reorder_level = int(reorder_level.strip())
        except ValueError as error:
            raise ValueError(
                "Quantity and reorder level must be whole numbers."
            ) from error

        if clean_quantity < 0:
            raise ValueError("Quantity cannot be negative.")

        if clean_reorder_level < 0:
            raise ValueError(
                "Reorder level cannot be negative."
            )

        return Product(
            id=product_id,
            category_id=category_id,
            supplier_id=supplier_id,
            name=clean_name,
            sku=clean_sku,
            description=clean_description,
            purchase_price=clean_purchase_price,
            sale_price=clean_sale_price,
            quantity=clean_quantity,
            reorder_level=clean_reorder_level,
            is_active=is_active,
        )