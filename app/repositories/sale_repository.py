from typing import Any

from app.config.database import Database
from app.models.sale import Sale, SaleItem


class SaleRepository:
    @staticmethod
    def get_all_sales() -> list[dict[str, Any]]:
        connection = Database.get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            cursor.execute(
                """
                SELECT
                    s.id,
                    s.invoice_number,
                    s.customer_id,
                    c.name AS customer_name,
                    s.subtotal,
                    s.discount,
                    s.grand_total,
                    s.amount_paid,
                    s.payment_method,
                    s.status,
                    s.created_by,
                    u.full_name AS created_by_name,
                    s.created_at
                FROM sales AS s
                LEFT JOIN customers AS c
                    ON c.id = s.customer_id
                INNER JOIN users AS u
                    ON u.id = s.created_by
                ORDER BY s.created_at DESC, s.id DESC
                """
            )

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def get_sale_items(
        sale_id: int,
    ) -> list[dict[str, Any]]:
        connection = Database.get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            cursor.execute(
                """
                SELECT
                    si.id,
                    si.sale_id,
                    si.product_id,
                    p.name AS product_name,
                    p.sku,
                    si.quantity,
                    si.unit_price,
                    si.line_total
                FROM sale_items AS si
                INNER JOIN products AS p
                    ON p.id = si.product_id
                WHERE si.sale_id = %s
                ORDER BY si.id ASC
                """,
                (sale_id,),
            )

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def get_available_products() -> list[dict[str, Any]]:
        connection = Database.get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            cursor.execute(
                """
                SELECT
                    id,
                    name,
                    sku,
                    sale_price,
                    quantity
                FROM products
                WHERE is_active = TRUE
                  AND quantity > 0
                ORDER BY name ASC
                """
            )

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def get_active_customers() -> list[dict[str, Any]]:
        connection = Database.get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            cursor.execute(
                """
                SELECT
                    id,
                    name,
                    phone
                FROM customers
                WHERE is_active = TRUE
                ORDER BY name ASC
                """
            )

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def create_sale(
        sale: Sale,
        items: list[SaleItem],
    ) -> int:
        connection = Database.get_connection()
        cursor = connection.cursor()

        try:
            connection.start_transaction()

            cursor.execute(
                """
                INSERT INTO sales (
                    invoice_number,
                    customer_id,
                    subtotal,
                    discount,
                    grand_total,
                    amount_paid,
                    payment_method,
                    status,
                    created_by
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                """,
                (
                    sale.invoice_number,
                    sale.customer_id,
                    sale.subtotal,
                    sale.discount,
                    sale.grand_total,
                    sale.amount_paid,
                    sale.payment_method,
                    sale.status,
                    sale.created_by,
                ),
            )

            sale_id = cursor.lastrowid

            for item in items:
                cursor.execute(
                    """
                    SELECT quantity
                    FROM products
                    WHERE id = %s
                    FOR UPDATE
                    """,
                    (item.product_id,),
                )

                product = cursor.fetchone()

                if product is None:
                    raise ValueError(
                        "One of the selected products no longer exists."
                    )

                available_quantity = int(product[0])

                if item.quantity > available_quantity:
                    raise ValueError(
                        "One of the selected products does not have "
                        "enough stock."
                    )

                cursor.execute(
                    """
                    INSERT INTO sale_items (
                        sale_id,
                        product_id,
                        quantity,
                        unit_price,
                        line_total
                    )
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (
                        sale_id,
                        item.product_id,
                        item.quantity,
                        item.unit_price,
                        item.line_total,
                    ),
                )

                cursor.execute(
                    """
                    UPDATE products
                    SET quantity = quantity - %s
                    WHERE id = %s
                    """,
                    (
                        item.quantity,
                        item.product_id,
                    ),
                )

            connection.commit()
            return sale_id

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()