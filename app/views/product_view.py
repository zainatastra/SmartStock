import tkinter as tk
from tkinter import messagebox, ttk

from app.services.category_service import CategoryService
from app.services.product_service import ProductService
from app.services.supplier_service import SupplierService


class ProductView:
    def __init__(self, root: tk.Tk) -> None:
        self.window = tk.Toplevel(root)
        self.window.title("SmartStock - Product Management")
        self.window.geometry("1250x720")
        self.window.minsize(1050, 620)

        self.selected_product_id: int | None = None
        self.category_map: dict[str, int] = {}
        self.supplier_map: dict[str, int] = {}

        self.name_var = tk.StringVar()
        self.sku_var = tk.StringVar()
        self.category_var = tk.StringVar()
        self.supplier_var = tk.StringVar()
        self.description_var = tk.StringVar()
        self.purchase_price_var = tk.StringVar()
        self.sale_price_var = tk.StringVar()
        self.quantity_var = tk.StringVar(value="0")
        self.reorder_level_var = tk.StringVar(value="5")
        self.is_active_var = tk.BooleanVar(value=True)

        self.build_interface()
        self.load_dropdowns()
        self.load_products()

    def build_interface(self) -> None:
        ttk.Label(
            self.window,
            text="Product Management",
            font=("Arial", 20, "bold"),
        ).pack(pady=(18, 5))

        ttk.Label(
            self.window,
            text="ZAIN UL ABIDEEN - FA21-BSSE-177",
            font=("Arial", 9),
        ).pack(pady=(0, 12))

        form_frame = ttk.LabelFrame(
            self.window,
            text="Product Details",
            padding=15,
        )
        form_frame.pack(fill="x", padx=25, pady=10)

        ttk.Label(form_frame, text="Product Name").grid(
            row=0, column=0, sticky="w", padx=5, pady=6
        )

        self.name_entry = ttk.Entry(
            form_frame,
            textvariable=self.name_var,
        )
        self.name_entry.grid(
            row=0, column=1, sticky="ew", padx=5, pady=6
        )

        ttk.Label(form_frame, text="SKU").grid(
            row=0, column=2, sticky="w", padx=5, pady=6
        )

        ttk.Entry(
            form_frame,
            textvariable=self.sku_var,
        ).grid(
            row=0, column=3, sticky="ew", padx=5, pady=6
        )

        ttk.Label(form_frame, text="Category").grid(
            row=1, column=0, sticky="w", padx=5, pady=6
        )

        self.category_combo = ttk.Combobox(
            form_frame,
            textvariable=self.category_var,
            state="readonly",
        )
        self.category_combo.grid(
            row=1, column=1, sticky="ew", padx=5, pady=6
        )

        ttk.Label(form_frame, text="Supplier").grid(
            row=1, column=2, sticky="w", padx=5, pady=6
        )

        self.supplier_combo = ttk.Combobox(
            form_frame,
            textvariable=self.supplier_var,
            state="readonly",
        )
        self.supplier_combo.grid(
            row=1, column=3, sticky="ew", padx=5, pady=6
        )

        ttk.Label(form_frame, text="Purchase Price").grid(
            row=2, column=0, sticky="w", padx=5, pady=6
        )

        ttk.Entry(
            form_frame,
            textvariable=self.purchase_price_var,
        ).grid(
            row=2, column=1, sticky="ew", padx=5, pady=6
        )

        ttk.Label(form_frame, text="Sale Price").grid(
            row=2, column=2, sticky="w", padx=5, pady=6
        )

        ttk.Entry(
            form_frame,
            textvariable=self.sale_price_var,
        ).grid(
            row=2, column=3, sticky="ew", padx=5, pady=6
        )

        ttk.Label(form_frame, text="Quantity").grid(
            row=3, column=0, sticky="w", padx=5, pady=6
        )

        ttk.Entry(
            form_frame,
            textvariable=self.quantity_var,
        ).grid(
            row=3, column=1, sticky="ew", padx=5, pady=6
        )

        ttk.Label(form_frame, text="Reorder Level").grid(
            row=3, column=2, sticky="w", padx=5, pady=6
        )

        ttk.Entry(
            form_frame,
            textvariable=self.reorder_level_var,
        ).grid(
            row=3, column=3, sticky="ew", padx=5, pady=6
        )

        ttk.Label(form_frame, text="Description").grid(
            row=4, column=0, sticky="w", padx=5, pady=6
        )

        ttk.Entry(
            form_frame,
            textvariable=self.description_var,
        ).grid(
            row=4,
            column=1,
            columnspan=3,
            sticky="ew",
            padx=5,
            pady=6,
        )

        ttk.Checkbutton(
            form_frame,
            text="Active Product",
            variable=self.is_active_var,
        ).grid(
            row=5,
            column=0,
            columnspan=2,
            sticky="w",
            padx=5,
            pady=8,
        )

        button_frame = ttk.Frame(form_frame)
        button_frame.grid(
            row=6,
            column=0,
            columnspan=4,
            pady=(10, 0),
        )

        ttk.Button(
            button_frame,
            text="Add",
            command=self.add_product,
        ).grid(row=0, column=0, padx=5)

        ttk.Button(
            button_frame,
            text="Update",
            command=self.update_product,
        ).grid(row=0, column=1, padx=5)

        ttk.Button(
            button_frame,
            text="Delete",
            command=self.delete_product,
        ).grid(row=0, column=2, padx=5)

        ttk.Button(
            button_frame,
            text="Clear",
            command=self.clear_form,
        ).grid(row=0, column=3, padx=5)

        form_frame.columnconfigure(1, weight=1)
        form_frame.columnconfigure(3, weight=1)

        table_frame = ttk.Frame(self.window)
        table_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(5, 20),
        )

        columns = (
            "id",
            "name",
            "sku",
            "category",
            "supplier",
            "purchase_price",
            "sale_price",
            "quantity",
            "reorder_level",
            "status",
        )

        self.product_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse",
        )

        headings = {
            "id": "ID",
            "name": "Product",
            "sku": "SKU",
            "category": "Category",
            "supplier": "Supplier",
            "purchase_price": "Purchase",
            "sale_price": "Sale",
            "quantity": "Quantity",
            "reorder_level": "Reorder",
            "status": "Status",
        }

        for column, heading in headings.items():
            self.product_table.heading(column, text=heading)

        widths = {
            "id": 45,
            "name": 170,
            "sku": 100,
            "category": 120,
            "supplier": 140,
            "purchase_price": 85,
            "sale_price": 85,
            "quantity": 75,
            "reorder_level": 75,
            "status": 75,
        }

        for column, width in widths.items():
            self.product_table.column(
                column,
                width=width,
                anchor="center" if column in {
                    "id",
                    "purchase_price",
                    "sale_price",
                    "quantity",
                    "reorder_level",
                    "status",
                } else "w",
            )

        vertical_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.product_table.yview,
        )

        horizontal_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="horizontal",
            command=self.product_table.xview,
        )

        self.product_table.configure(
            yscrollcommand=vertical_scrollbar.set,
            xscrollcommand=horizontal_scrollbar.set,
        )

        self.product_table.grid(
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

        table_frame.rowconfigure(0, weight=1)
        table_frame.columnconfigure(0, weight=1)

        self.product_table.bind(
            "<<TreeviewSelect>>",
            self.on_product_selected,
        )

    def load_dropdowns(self) -> None:
        try:
            categories = CategoryService.get_all()
            suppliers = SupplierService.get_all()

            self.category_map = {
                category["name"]: category["id"]
                for category in categories
            }

            self.supplier_map = {
                supplier["name"]: supplier["id"]
                for supplier in suppliers
                if supplier["is_active"]
            }

            self.category_combo["values"] = list(
                self.category_map.keys()
            )

            self.supplier_combo["values"] = [
                "No Supplier",
                *self.supplier_map.keys(),
            ]

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to load categories or suppliers:\n{error}",
                parent=self.window,
            )

    def load_products(self) -> None:
        for item in self.product_table.get_children():
            self.product_table.delete(item)

        try:
            products = ProductService.get_all()

            for product in products:
                self.product_table.insert(
                    "",
                    "end",
                    values=(
                        product["id"],
                        product["name"],
                        product["sku"],
                        product["category_name"],
                        product["supplier_name"] or "No Supplier",
                        product["purchase_price"],
                        product["sale_price"],
                        product["quantity"],
                        product["reorder_level"],
                        "Active" if product["is_active"] else "Inactive",
                    ),
                )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to load products:\n{error}",
                parent=self.window,
            )

    def get_category_id(self) -> int:
        category_name = self.category_var.get()

        if category_name not in self.category_map:
            raise ValueError("Please select a category.")

        return self.category_map[category_name]

    def get_supplier_id(self) -> int | None:
        supplier_name = self.supplier_var.get()

        if supplier_name in ("", "No Supplier"):
            return None

        if supplier_name not in self.supplier_map:
            raise ValueError("Please select a valid supplier.")

        return self.supplier_map[supplier_name]

    def add_product(self) -> None:
        try:
            ProductService.create(
                category_id=self.get_category_id(),
                supplier_id=self.get_supplier_id(),
                name=self.name_var.get(),
                sku=self.sku_var.get(),
                description=self.description_var.get(),
                purchase_price=self.purchase_price_var.get(),
                sale_price=self.sale_price_var.get(),
                quantity=self.quantity_var.get(),
                reorder_level=self.reorder_level_var.get(),
                is_active=self.is_active_var.get(),
            )

            messagebox.showinfo(
                "Success",
                "Product added successfully.",
                parent=self.window,
            )

            self.clear_form()
            self.load_products()

        except ValueError as error:
            messagebox.showwarning(
                "Validation Error",
                str(error),
                parent=self.window,
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to add product:\n{error}",
                parent=self.window,
            )

    def update_product(self) -> None:
        if self.selected_product_id is None:
            messagebox.showwarning(
                "Selection Required",
                "Please select a product to update.",
                parent=self.window,
            )
            return

        try:
            ProductService.update(
                product_id=self.selected_product_id,
                category_id=self.get_category_id(),
                supplier_id=self.get_supplier_id(),
                name=self.name_var.get(),
                sku=self.sku_var.get(),
                description=self.description_var.get(),
                purchase_price=self.purchase_price_var.get(),
                sale_price=self.sale_price_var.get(),
                quantity=self.quantity_var.get(),
                reorder_level=self.reorder_level_var.get(),
                is_active=self.is_active_var.get(),
            )

            messagebox.showinfo(
                "Success",
                "Product updated successfully.",
                parent=self.window,
            )

            self.clear_form()
            self.load_products()

        except ValueError as error:
            messagebox.showwarning(
                "Validation Error",
                str(error),
                parent=self.window,
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to update product:\n{error}",
                parent=self.window,
            )

    def delete_product(self) -> None:
        if self.selected_product_id is None:
            messagebox.showwarning(
                "Selection Required",
                "Please select a product to delete.",
                parent=self.window,
            )
            return

        confirmed = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this product?",
            parent=self.window,
        )

        if not confirmed:
            return

        try:
            ProductService.delete(self.selected_product_id)

            messagebox.showinfo(
                "Success",
                "Product deleted successfully.",
                parent=self.window,
            )

            self.clear_form()
            self.load_products()

        except ValueError as error:
            messagebox.showwarning(
                "Cannot Delete",
                str(error),
                parent=self.window,
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to delete product:\n{error}",
                parent=self.window,
            )

    def on_product_selected(
        self,
        event: tk.Event,
    ) -> None:
        selected_items = self.product_table.selection()

        if not selected_items:
            return

        values = self.product_table.item(
            selected_items[0],
            "values",
        )

        self.selected_product_id = int(values[0])
        self.name_var.set(values[1])
        self.sku_var.set(values[2])
        self.category_var.set(values[3])
        self.supplier_var.set(values[4])
        self.purchase_price_var.set(values[5])
        self.sale_price_var.set(values[6])
        self.quantity_var.set(values[7])
        self.reorder_level_var.set(values[8])
        self.is_active_var.set(values[9] == "Active")

    def clear_form(self) -> None:
        self.selected_product_id = None

        self.name_var.set("")
        self.sku_var.set("")
        self.category_var.set("")
        self.supplier_var.set("No Supplier")
        self.description_var.set("")
        self.purchase_price_var.set("")
        self.sale_price_var.set("")
        self.quantity_var.set("0")
        self.reorder_level_var.set("5")
        self.is_active_var.set(True)

        for selected_item in self.product_table.selection():
            self.product_table.selection_remove(selected_item)

        self.name_entry.focus()