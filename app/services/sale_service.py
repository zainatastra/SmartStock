from datetime import datetime
from decimal import Decimal, InvalidOperation

from mysql.connector import IntegrityError

from app.models.sale import Sale, SaleItem
from app.repositories.sale_repository import SaleRepository


class SaleService:
    VALID_PAYMENT_METHODS = {
        "cash",
        "card",
        "bank_transfer",
    }

    @staticmethod
    def get_all_sales() -> list[dict]:
        return SaleRepository.get_all_sales()

    @staticmethod
    def get_sale_items(sale_id: int) -> list[dict]:
        if sale_id <= 0:
            raise ValueError("A valid sale must be selected.")

        return SaleRepository.get_sale_items(sale_id)

    @staticmethod
    def get_available_products() -> list[dict]:
        return SaleRepository.get_available_products()

    @staticmethod
    def get_active_customers() -> list[dict]:
        return SaleRepository.get_active_customers()

    @staticmethod
    def create_sale(
        customer_id: int | None,
        cart_items: list[dict],
        discount: str,
        amount_paid: str,
        payment_method: str,
        created_by: int,
    ) -> int:
        if customer_id is not None and customer_id <= 0:
            raise ValueError("Please select a valid customer.")

        if not cart_items:
            raise ValueError(
                "Please add at least one product to the invoice."
            )

        clean_payment_method = payment_method.strip().lower()

        if clean_payment_method not in SaleService.VALID_PAYMENT_METHODS:
            raise ValueError(
                "Please select a valid payment method."
            )

        if created_by <= 0:
            raise ValueError("A valid user is required.")

        try:
            clean_discount = Decimal(discount.strip() or "0")
            clean_amount_paid = Decimal(amount_paid.strip() or "0")
        except InvalidOperation as error:
            raise ValueError(
                "Discount and amount paid must be valid numbers."
            ) from error

        if clean_discount < 0:
            raise ValueError("Discount cannot be negative.")

        if clean_amount_paid < 0:
            raise ValueError("Amount paid cannot be negative.")

        sale_items: list[SaleItem] = []
        subtotal = Decimal("0.00")

        for cart_item in cart_items:
            try:
                product_id = int(cart_item["product_id"])
                quantity = int(cart_item["quantity"])
                unit_price = Decimal(str(cart_item["unit_price"]))
            except (
                KeyError,
                TypeError,
                ValueError,
                InvalidOperation,
            ) as error:
                raise ValueError(
                    "One of the invoice items is invalid."
                ) from error

            if product_id <= 0:
                raise ValueError(
                    "One of the selected products is invalid."
                )

            if quantity <= 0:
                raise ValueError(
                    "Product quantity must be greater than zero."
                )

            if unit_price < 0:
                raise ValueError(
                    "Product unit price cannot be negative."
                )

            line_total = unit_price * quantity
            subtotal += line_total

            sale_items.append(
                SaleItem(
                    product_id=product_id,
                    quantity=quantity,
                    unit_price=unit_price,
                    line_total=line_total,
                )
            )

        if clean_discount > subtotal:
            raise ValueError(
                "Discount cannot exceed the invoice subtotal."
            )

        grand_total = subtotal - clean_discount

        if clean_amount_paid > grand_total:
            raise ValueError(
                "Amount paid cannot exceed the grand total."
            )

        invoice_number = SaleService.generate_invoice_number()

        sale = Sale(
            id=None,
            invoice_number=invoice_number,
            customer_id=customer_id,
            subtotal=subtotal,
            discount=clean_discount,
            grand_total=grand_total,
            amount_paid=clean_amount_paid,
            payment_method=clean_payment_method,
            status="completed",
            created_by=created_by,
        )

        try:
            return SaleRepository.create_sale(
                sale,
                sale_items,
            )

        except IntegrityError as error:
            if error.errno == 1062:
                raise ValueError(
                    "The invoice number already exists. Please try again."
                ) from error
            raise

    @staticmethod
    def generate_invoice_number() -> str:
        timestamp = datetime.now().strftime(
            "%Y%m%d%H%M%S%f"
        )

        return f"INV-{timestamp}"