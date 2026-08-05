import unittest

from app.services.product_service import ProductService


class TestProductService(unittest.TestCase):
    def test_product_name_is_required(self) -> None:
        with self.assertRaisesRegex(
            ValueError,
            "Product name is required.",
        ):
            ProductService._build_product(
                product_id=None,
                category_id=1,
                supplier_id=None,
                name="",
                sku="LAP-001",
                description="",
                purchase_price="100",
                sale_price="120",
                quantity="5",
                reorder_level="2",
                is_active=True,
            )

    def test_product_sku_is_required(self) -> None:
        with self.assertRaisesRegex(
            ValueError,
            "Product SKU is required.",
        ):
            ProductService._build_product(
                product_id=None,
                category_id=1,
                supplier_id=None,
                name="Laptop",
                sku="",
                description="",
                purchase_price="100",
                sale_price="120",
                quantity="5",
                reorder_level="2",
                is_active=True,
            )

    def test_negative_purchase_price_is_rejected(self) -> None:
        with self.assertRaisesRegex(
            ValueError,
            "Purchase price cannot be negative.",
        ):
            ProductService._build_product(
                product_id=None,
                category_id=1,
                supplier_id=None,
                name="Laptop",
                sku="LAP-001",
                description="",
                purchase_price="-100",
                sale_price="120",
                quantity="5",
                reorder_level="2",
                is_active=True,
            )

    def test_negative_quantity_is_rejected(self) -> None:
        with self.assertRaisesRegex(
            ValueError,
            "Quantity cannot be negative.",
        ):
            ProductService._build_product(
                product_id=None,
                category_id=1,
                supplier_id=None,
                name="Laptop",
                sku="LAP-001",
                description="",
                purchase_price="100",
                sale_price="120",
                quantity="-1",
                reorder_level="2",
                is_active=True,
            )

    def test_valid_product_is_created(self) -> None:
        product = ProductService._build_product(
            product_id=None,
            category_id=1,
            supplier_id=None,
            name=" Laptop ",
            sku=" lap-001 ",
            description=" Business laptop ",
            purchase_price="100",
            sale_price="120",
            quantity="5",
            reorder_level="2",
            is_active=True,
        )

        self.assertEqual(product.name, "Laptop")
        self.assertEqual(product.sku, "LAP-001")
        self.assertEqual(product.quantity, 5)
        self.assertEqual(product.reorder_level, 2)


if __name__ == "__main__":
    unittest.main()