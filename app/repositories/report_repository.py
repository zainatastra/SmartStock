from typing import Any

from app.config.database import Database


class ReportRepository:
    @staticmethod
    def get_summary() -> dict[str, Any]:
        connection = Database.get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            cursor.execute(
                """
                SELECT
                    COUNT(*) AS total_products,
                    COALESCE(SUM(quantity), 0) AS total_stock_units,
                    COALESCE(
                        SUM(quantity * purchase_price),
                        0
                    ) AS stock_value,
                    SUM(
                        CASE
                            WHEN quantity <= reorder_level
                            THEN 1
                            ELSE 0
                        END
                    ) AS low_stock_products
                FROM products
                WHERE is_active = TRUE
                """
            )

            inventory_summary = cursor.fetchone()

            cursor.execute(
                """
                SELECT
                    COUNT(*) AS total_sales,
                    COALESCE(SUM(grand_total), 0) AS total_revenue,
                    COALESCE(SUM(amount_paid), 0) AS total_received,
                    COALESCE(
                        SUM(grand_total - amount_paid),
                        0
                    ) AS total_outstanding
                FROM sales
                WHERE status = 'completed'
                """
            )

            sales_summary = cursor.fetchone()

            return {
                **inventory_summary,
                **sales_summary,
            }

        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def get_low_stock_products() -> list[dict[str, Any]]:
        connection = Database.get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            cursor.execute(
                """
                SELECT
                    p.id,
                    p.name,
                    p.sku,
                    c.name AS category_name,
                    p.quantity,
                    p.reorder_level
                FROM products AS p
                INNER JOIN categories AS c
                    ON c.id = p.category_id
                WHERE p.is_active = TRUE
                  AND p.quantity <= p.reorder_level
                ORDER BY p.quantity ASC, p.name ASC
                """
            )

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def get_sales_report() -> list[dict[str, Any]]:
        connection = Database.get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            cursor.execute(
                """
                SELECT
                    s.id,
                    s.invoice_number,
                    COALESCE(
                        c.name,
                        'Walk-in Customer'
                    ) AS customer_name,
                    s.subtotal,
                    s.discount,
                    s.grand_total,
                    s.amount_paid,
                    (
                        s.grand_total - s.amount_paid
                    ) AS outstanding,
                    s.payment_method,
                    s.created_at
                FROM sales AS s
                LEFT JOIN customers AS c
                    ON c.id = s.customer_id
                WHERE s.status = 'completed'
                ORDER BY s.created_at DESC, s.id DESC
                """
            )

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def get_stock_report() -> list[dict[str, Any]]:
        connection = Database.get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            cursor.execute(
                """
                SELECT
                    p.id,
                    p.name,
                    p.sku,
                    c.name AS category_name,
                    COALESCE(
                        s.name,
                        'No Supplier'
                    ) AS supplier_name,
                    p.purchase_price,
                    p.sale_price,
                    p.quantity,
                    p.reorder_level,
                    (
                        p.purchase_price * p.quantity
                    ) AS stock_value
                FROM products AS p
                INNER JOIN categories AS c
                    ON c.id = p.category_id
                LEFT JOIN suppliers AS s
                    ON s.id = p.supplier_id
                WHERE p.is_active = TRUE
                ORDER BY p.name ASC
                """
            )

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()