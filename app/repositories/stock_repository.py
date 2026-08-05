from decimal import Decimal
from typing import Any

from app.config.database import Database
from app.models.stock_transaction import StockTransaction


class StockRepository:
    @staticmethod
    def get_all_transactions() -> list[dict[str, Any]]:
        connection = Database.get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            cursor.execute(
                """
                SELECT
                    st.id,
                    st.product_id,
                    p.name AS product_name,
                    p.sku,
                    st.supplier_id,
                    s.name AS supplier_name,
                    st.transaction_type,
                    st.quantity,
                    st.unit_cost,
                    st.reference_note,
                    st.created_by,
                    u.full_name AS created_by_name,
                    st.created_at
                FROM stock_transactions AS st
                INNER JOIN products AS p
                    ON p.id = st.product_id
                LEFT JOIN suppliers AS s
                    ON s.id = st.supplier_id
                INNER JOIN users AS u
                    ON u.id = st.created_by
                ORDER BY st.created_at DESC, st.id DESC
                """
            )

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def create_transaction(
        transaction: StockTransaction,
    ) -> int:
        connection = Database.get_connection()
        cursor = connection.cursor()

        try:
            connection.start_transaction()

            cursor.execute(
                """
                SELECT quantity
                FROM products
                WHERE id = %s
                FOR UPDATE
                """,
                (transaction.product_id,),
            )

            product = cursor.fetchone()

            if product is None:
                raise ValueError("Selected product does not exist.")

            current_quantity = int(product[0])

            if transaction.transaction_type == "stock_in":
                new_quantity = current_quantity + transaction.quantity

            elif transaction.transaction_type == "stock_out":
                if transaction.quantity > current_quantity:
                    raise ValueError(
                        "Stock-out quantity cannot exceed available stock."
                    )

                new_quantity = current_quantity - transaction.quantity

            elif transaction.transaction_type == "adjustment":
                new_quantity = transaction.quantity

            else:
                raise ValueError("Invalid stock transaction type.")

            cursor.execute(
                """
                INSERT INTO stock_transactions (
                    product_id,
                    supplier_id,
                    transaction_type,
                    quantity,
                    unit_cost,
                    reference_note,
                    created_by
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                """,
                (
                    transaction.product_id,
                    transaction.supplier_id,
                    transaction.transaction_type,
                    transaction.quantity,
                    transaction.unit_cost,
                    transaction.reference_note,
                    transaction.created_by,
                ),
            )

            transaction_id = cursor.lastrowid

            cursor.execute(
                """
                UPDATE products
                SET quantity = %s
                WHERE id = %s
                """,
                (
                    new_quantity,
                    transaction.product_id,
                ),
            )

            connection.commit()
            return transaction_id

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def get_active_products() -> list[dict[str, Any]]:
        connection = Database.get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            cursor.execute(
                """
                SELECT
                    id,
                    name,
                    sku,
                    quantity,
                    purchase_price
                FROM products
                WHERE is_active = TRUE
                ORDER BY name ASC
                """
            )

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def get_active_suppliers() -> list[dict[str, Any]]:
        connection = Database.get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            cursor.execute(
                """
                SELECT
                    id,
                    name
                FROM suppliers
                WHERE is_active = TRUE
                ORDER BY name ASC
                """
            )

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()