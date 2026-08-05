from typing import Any

from app.config.database import Database
from app.models.product import Product


class ProductRepository:
    @staticmethod
    def get_all() -> list[dict[str, Any]]:
        connection = Database.get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            cursor.execute(
                """
                SELECT
                    p.id,
                    p.category_id,
                    c.name AS category_name,
                    p.supplier_id,
                    s.name AS supplier_name,
                    p.name,
                    p.sku,
                    p.description,
                    p.purchase_price,
                    p.sale_price,
                    p.quantity,
                    p.reorder_level,
                    p.is_active,
                    p.created_at,
                    p.updated_at
                FROM products AS p
                INNER JOIN categories AS c
                    ON c.id = p.category_id
                LEFT JOIN suppliers AS s
                    ON s.id = p.supplier_id
                ORDER BY p.name ASC
                """
            )

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def create(product: Product) -> int:
        connection = Database.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                INSERT INTO products (
                    category_id,
                    supplier_id,
                    name,
                    sku,
                    description,
                    purchase_price,
                    sale_price,
                    quantity,
                    reorder_level,
                    is_active
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """,
                (
                    product.category_id,
                    product.supplier_id,
                    product.name,
                    product.sku,
                    product.description,
                    product.purchase_price,
                    product.sale_price,
                    product.quantity,
                    product.reorder_level,
                    product.is_active,
                ),
            )

            connection.commit()
            return cursor.lastrowid

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def update(product: Product) -> bool:
        if product.id is None:
            raise ValueError("Product ID is required for update.")

        connection = Database.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                UPDATE products
                SET
                    category_id = %s,
                    supplier_id = %s,
                    name = %s,
                    sku = %s,
                    description = %s,
                    purchase_price = %s,
                    sale_price = %s,
                    quantity = %s,
                    reorder_level = %s,
                    is_active = %s
                WHERE id = %s
                """,
                (
                    product.category_id,
                    product.supplier_id,
                    product.name,
                    product.sku,
                    product.description,
                    product.purchase_price,
                    product.sale_price,
                    product.quantity,
                    product.reorder_level,
                    product.is_active,
                    product.id,
                ),
            )

            connection.commit()
            return cursor.rowcount > 0

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def delete(product_id: int) -> bool:
        connection = Database.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                DELETE FROM products
                WHERE id = %s
                """,
                (product_id,),
            )

            connection.commit()
            return cursor.rowcount > 0

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()