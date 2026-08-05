import tkinter as tk
from decimal import Decimal
from tkinter import messagebox, ttk

from app.services.sale_service import SaleService


class SaleView:
    PAYMENT_METHODS = {
        "Cash": "cash",
        "Card": "card",
        "Bank Transfer": "bank_transfer",
    }

    def __init__(
        self,
        root: tk.Tk,
        user: dict,
    ) -> None:
        self.window = tk.Toplevel(root)
        self.window.title("SmartStock - Sales and Invoices")
        self.window.geometry("1280x760")
        self.window.minsize(1100, 650)

        self.user = user
        self.cart_items: list[dict] = []

        self.product_map: dict[str, dict] = {}
        self.customer_map: dict[str, int] = {}

        self.product_var = tk.StringVar()
        self.customer_var = tk.StringVar(value="Walk-in Customer")
        self.quantity_var = tk.StringVar(value="1")
        self.discount_var = tk.StringVar(value="0")
        self.amount_paid_var = tk.StringVar(value="0")
        self.payment_method_var = tk.StringVar(value="Cash")

        self.subtotal_var = tk.StringVar(value="Subtotal: 0.00")
        self.grand_total_var = tk.StringVar(value="Grand Total: 0.00")

        self.build_interface()
        self.load_dropdowns()
        self.load_sales()

    def build_interface(self) -> None:
        ttk.Label(
            self.window,
            text="Sales and Invoices",
            font=("Arial", 20, "bold"),
        ).pack(pady=(15, 4))

        ttk.Label(
            self.window,
            text="ZAIN UL ABIDEEN - FA21-BSSE-177",
            font=("Arial", 9),
        ).pack(pady=(0, 10))

        invoice_frame = ttk.LabelFrame(
            self.window,
            text="Create Invoice",
            padding=15,
        )
        invoice_frame.pack(
            fill="x",
            padx=20,
            pady=8,
        )

        ttk.Label(
            invoice_frame,
            text="Customer",
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=5,
            pady=6,
        )

        self.customer_combo = ttk.Combobox(
            invoice_frame,
            textvariable=self.customer_var,
            state="readonly",
        )
        self.customer_combo.grid(
            row=0,
            column=1,
            sticky="ew",
            padx=5,
            pady=6,
        )

        ttk.Label(
            invoice_frame,
            text="Product",
        ).grid(
            row=0,
            column=2,
            sticky="w",
            padx=5,
            pady=6,
        )

        self.product_combo = ttk.Combobox(
            invoice_frame,
            textvariable=self.product_var,
            state="readonly",
        )
        self.product_combo.grid(
            row=0,
            column=3,
            sticky="ew",
            padx=5,
            pady=6,
        )

        ttk.Label(
            invoice_frame,
            text="Quantity",
        ).grid(
            row=1,
            column=0,
            sticky="w",
            padx=5,
            pady=6,
        )

        ttk.Entry(
            invoice_frame,
            textvariable=self.quantity_var,
        ).grid(
            row=1,
            column=1,
            sticky="ew",
            padx=5,
            pady=6,
        )

        ttk.Button(
            invoice_frame,
            text="Add Product",
            command=self.add_to_cart,
        ).grid(
            row=1,
            column=2,
            columnspan=2,
            padx=5,
            pady=6,
        )

        invoice_frame.columnconfigure(1, weight=1)
        invoice_frame.columnconfigure(3, weight=1)

        cart_frame = ttk.LabelFrame(
            self.window,
            text="Invoice Items",
            padding=10,
        )
        cart_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=8,
        )

        cart_columns = (
            "product_id",
            "product",
            "sku",
            "quantity",
            "unit_price",
            "line_total",
        )

        self.cart_table = ttk.Treeview(
            cart_frame,
            columns=cart_columns,
            show="headings",
            height=8,
        )

        cart_headings = {
            "product_id": "Product ID",
            "product": "Product",
            "sku": "SKU",
            "quantity": "Quantity",
            "unit_price": "Unit Price",
            "line_total": "Line Total",
        }

        for column, heading in cart_headings.items():
            self.cart_table.heading(
                column,
                text=heading,
            )

        self.cart_table.column(
            "product_id",
            width=80,
            anchor="center",
        )
        self.cart_table.column(
            "product",
            width=220,
        )
        self.cart_table.column(
            "sku",
            width=120,
        )
        self.cart_table.column(
            "quantity",
            width=90,
            anchor="center",
        )
        self.cart_table.column(
            "unit_price",
            width=110,
            anchor="center",
        )
        self.cart_table.column(
            "line_total",
            width=120,
            anchor="center",
        )

        cart_scrollbar = ttk.Scrollbar(
            cart_frame,
            orient="vertical",
            command=self.cart_table.yview,
        )

        self.cart_table.configure(
            yscrollcommand=cart_scrollbar.set,
        )

        self.cart_table.grid(
            row=0,
            column=0,
            sticky="nsew",
        )

        cart_scrollbar.grid(
            row=0,
            column=1,
            sticky="ns",
        )

        cart_frame.rowconfigure(0, weight=1)
        cart_frame.columnconfigure(0, weight=1)

        cart_button_frame = ttk.Frame(cart_frame)
        cart_button_frame.grid(
            row=1,
            column=0,
            pady=(8, 0),
        )

        ttk.Button(
            cart_button_frame,
            text="Remove Selected",
            command=self.remove_selected_item,
        ).grid(
            row=0,
            column=0,
            padx=5,
        )

        ttk.Button(
            cart_button_frame,
            text="Clear Cart",
            command=self.clear_cart,
        ).grid(
            row=0,
            column=1,
            padx=5,
        )

        payment_frame = ttk.LabelFrame(
            self.window,
            text="Payment Details",
            padding=15,
        )
        payment_frame.pack(
            fill="x",
            padx=20,
            pady=8,
        )

        ttk.Label(
            payment_frame,
            text="Discount",
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=5,
            pady=6,
        )

        discount_entry = ttk.Entry(
            payment_frame,
            textvariable=self.discount_var,
        )
        discount_entry.grid(
            row=0,
            column=1,
            sticky="ew",
            padx=5,
            pady=6,
        )
        discount_entry.bind(
            "<KeyRelease>",
            self.on_total_changed,
        )

        ttk.Label(
            payment_frame,
            text="Amount Paid",
        ).grid(
            row=0,
            column=2,
            sticky="w",
            padx=5,
            pady=6,
        )

        ttk.Entry(
            payment_frame,
            textvariable=self.amount_paid_var,
        ).grid(
            row=0,
            column=3,
            sticky="ew",
            padx=5,
            pady=6,
        )

        ttk.Label(
            payment_frame,
            text="Payment Method",
        ).grid(
            row=1,
            column=0,
            sticky="w",
            padx=5,
            pady=6,
        )

        ttk.Combobox(
            payment_frame,
            textvariable=self.payment_method_var,
            values=list(self.PAYMENT_METHODS.keys()),
            state="readonly",
        ).grid(
            row=1,
            column=1,
            sticky="ew",
            padx=5,
            pady=6,
        )

        ttk.Label(
            payment_frame,
            textvariable=self.subtotal_var,
            font=("Arial", 11, "bold"),
        ).grid(
            row=1,
            column=2,
            sticky="e",
            padx=5,
            pady=6,
        )

        ttk.Label(
            payment_frame,
            textvariable=self.grand_total_var,
            font=("Arial", 11, "bold"),
        ).grid(
            row=1,
            column=3,
            sticky="e",
            padx=5,
            pady=6,
        )

        ttk.Button(
            payment_frame,
            text="Complete Sale",
            command=self.complete_sale,
        ).grid(
            row=2,
            column=0,
            columnspan=4,
            pady=(10, 0),
        )

        payment_frame.columnconfigure(1, weight=1)
        payment_frame.columnconfigure(3, weight=1)

        history_frame = ttk.LabelFrame(
            self.window,
            text="Sales History",
            padding=10,
        )
        history_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(8, 20),
        )

        history_columns = (
            "id",
            "invoice",
            "customer",
            "subtotal",
            "discount",
            "grand_total",
            "amount_paid",
            "payment_method",
            "status",
            "created_by",
            "created_at",
        )

        self.sales_table = ttk.Treeview(
            history_frame,
            columns=history_columns,
            show="headings",
            height=7,
        )

        history_headings = {
            "id": "ID",
            "invoice": "Invoice",
            "customer": "Customer",
            "subtotal": "Subtotal",
            "discount": "Discount",
            "grand_total": "Grand Total",
            "amount_paid": "Paid",
            "payment_method": "Payment",
            "status": "Status",
            "created_by": "Created By",
            "created_at": "Created At",
        }

        for column, heading in history_headings.items():
            self.sales_table.heading(
                column,
                text=heading,
            )

        widths = {
            "id": 50,
            "invoice": 180,
            "customer": 150,
            "subtotal": 90,
            "discount": 80,
            "grand_total": 100,
            "amount_paid": 90,
            "payment_method": 110,
            "status": 90,
            "created_by": 130,
            "created_at": 140,
        }

        for column, width in widths.items():
            self.sales_table.column(
                column,
                width=width,
                anchor="center",
            )

        vertical_scrollbar = ttk.Scrollbar(
            history_frame,
            orient="vertical",
            command=self.sales_table.yview,
        )

        horizontal_scrollbar = ttk.Scrollbar(
            history_frame,
            orient="horizontal",
            command=self.sales_table.xview,
        )

        self.sales_table.configure(
            yscrollcommand=vertical_scrollbar.set,
            xscrollcommand=horizontal_scrollbar.set,
        )

        self.sales_table.grid(
            row=0,
            column=0,
            sticky="nsew",
        )

        vertical_scrollbar.grid(
            row=0,
            column=1,
            sticky="ns",
        )

        horizontal_scrollbar.grid(
            row=1,
            column=0,
            sticky="ew",
        )

        history_frame.rowconfigure(0, weight=1)
        history_frame.columnconfigure(0, weight=1)

    def load_dropdowns(self) -> None:
        try:
            products = SaleService.get_available_products()
            customers = SaleService.get_active_customers()

            self.product_map.clear()

            for product in products:
                label = (
                    f"{product['name']} ({product['sku']}) "
                    f"- Stock: {product['quantity']}"
                )

                self.product_map[label] = product

            self.customer_map = {
                customer["name"]: customer["id"]
                for customer in customers
            }

            self.product_combo["values"] = list(
                self.product_map.keys()
            )

            self.customer_combo["values"] = [
                "Walk-in Customer",
                *self.customer_map.keys(),
            ]

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to load products or customers:\n{error}",
                parent=self.window,
            )

    def load_sales(self) -> None:
        for item in self.sales_table.get_children():
            self.sales_table.delete(item)

        try:
            sales = SaleService.get_all_sales()

            for sale in sales:
                created_at = sale["created_at"]

                self.sales_table.insert(
                    "",
                    "end",
                    values=(
                        sale["id"],
                        sale["invoice_number"],
                        sale["customer_name"] or "Walk-in Customer",
                        sale["subtotal"],
                        sale["discount"],
                        sale["grand_total"],
                        sale["amount_paid"],
                        sale["payment_method"].replace("_", " ").title(),
                        sale["status"].title(),
                        sale["created_by_name"],
                        created_at.strftime("%Y-%m-%d %H:%M")
                        if created_at
                        else "",
                    ),
                )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to load sales:\n{error}",
                parent=self.window,
            )

    def add_to_cart(self) -> None:
        product_label = self.product_var.get()

        if product_label not in self.product_map:
            messagebox.showwarning(
                "Validation Error",
                "Please select a product.",
                parent=self.window,
            )
            return

        try:
            quantity = int(self.quantity_var.get().strip())
        except ValueError:
            messagebox.showwarning(
                "Validation Error",
                "Quantity must be a whole number.",
                parent=self.window,
            )
            return

        if quantity <= 0:
            messagebox.showwarning(
                "Validation Error",
                "Quantity must be greater than zero.",
                parent=self.window,
            )
            return

        product = self.product_map[product_label]

        existing_quantity = sum(
            item["quantity"]
            for item in self.cart_items
            if item["product_id"] == product["id"]
        )

        if existing_quantity + quantity > product["quantity"]:
            messagebox.showwarning(
                "Insufficient Stock",
                "Requested quantity exceeds available stock.",
                parent=self.window,
            )
            return

        unit_price = Decimal(str(product["sale_price"]))

        self.cart_items.append(
            {
                "product_id": product["id"],
                "product_name": product["name"],
                "sku": product["sku"],
                "quantity": quantity,
                "unit_price": unit_price,
            }
        )

        self.refresh_cart()
        self.product_var.set("")
        self.quantity_var.set("1")

    def refresh_cart(self) -> None:
        for item in self.cart_table.get_children():
            self.cart_table.delete(item)

        for index, item in enumerate(self.cart_items):
            line_total = (
                Decimal(str(item["unit_price"]))
                * item["quantity"]
            )

            self.cart_table.insert(
                "",
                "end",
                iid=str(index),
                values=(
                    item["product_id"],
                    item["product_name"],
                    item["sku"],
                    item["quantity"],
                    item["unit_price"],
                    line_total,
                ),
            )

        self.update_totals()

    def update_totals(self) -> None:
        subtotal = sum(
            (
                Decimal(str(item["unit_price"]))
                * item["quantity"]
                for item in self.cart_items
            ),
            Decimal("0.00"),
        )

        try:
            discount = Decimal(
                self.discount_var.get().strip() or "0"
            )
        except Exception:
            discount = Decimal("0.00")

        grand_total = subtotal - discount

        if grand_total < 0:
            grand_total = Decimal("0.00")

        self.subtotal_var.set(
            f"Subtotal: {subtotal:.2f}"
        )
        self.grand_total_var.set(
            f"Grand Total: {grand_total:.2f}"
        )

    def on_total_changed(
        self,
        event: tk.Event,
    ) -> None:
        self.update_totals()

    def remove_selected_item(self) -> None:
        selected_items = self.cart_table.selection()

        if not selected_items:
            messagebox.showwarning(
                "Selection Required",
                "Please select an invoice item to remove.",
                parent=self.window,
            )
            return

        selected_index = int(selected_items[0])

        if 0 <= selected_index < len(self.cart_items):
            self.cart_items.pop(selected_index)

        self.refresh_cart()

    def clear_cart(self) -> None:
        self.cart_items.clear()
        self.refresh_cart()

    def get_customer_id(self) -> int | None:
        customer_name = self.customer_var.get()

        if customer_name in ("", "Walk-in Customer"):
            return None

        if customer_name not in self.customer_map:
            raise ValueError("Please select a valid customer.")

        return self.customer_map[customer_name]

    def complete_sale(self) -> None:
        try:
            sale_id = SaleService.create_sale(
                customer_id=self.get_customer_id(),
                cart_items=self.cart_items,
                discount=self.discount_var.get(),
                amount_paid=self.amount_paid_var.get(),
                payment_method=self.PAYMENT_METHODS.get(
                    self.payment_method_var.get(),
                    "",
                ),
                created_by=self.user["id"],
            )

            messagebox.showinfo(
                "Sale Completed",
                f"Sale saved successfully.\nSale ID: {sale_id}",
                parent=self.window,
            )

            self.cart_items.clear()
            self.customer_var.set("Walk-in Customer")
            self.product_var.set("")
            self.quantity_var.set("1")
            self.discount_var.set("0")
            self.amount_paid_var.set("0")
            self.payment_method_var.set("Cash")

            self.refresh_cart()
            self.load_dropdowns()
            self.load_sales()

        except ValueError as error:
            messagebox.showwarning(
                "Validation Error",
                str(error),
                parent=self.window,
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to complete sale:\n{error}",
                parent=self.window,
            )