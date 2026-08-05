import tkinter as tk
from tkinter import messagebox, ttk

from app.services.stock_service import StockService


class StockView:
    TRANSACTION_LABELS = {
        "Stock In": "stock_in",
        "Stock Out": "stock_out",
        "Adjustment": "adjustment",
    }

    def __init__(
        self,
        root: tk.Tk,
        user: dict,
    ) -> None:
        self.window = tk.Toplevel(root)
        self.window.title("SmartStock - Stock Management")
        self.window.geometry("1200x700")
        self.window.minsize(1000, 600)

        self.user = user

        self.product_map: dict[str, int] = {}
        self.product_details: dict[int, dict] = {}
        self.supplier_map: dict[str, int] = {}

        self.product_var = tk.StringVar()
        self.supplier_var = tk.StringVar(value="No Supplier")
        self.transaction_type_var = tk.StringVar(value="Stock In")
        self.quantity_var = tk.StringVar()
        self.unit_cost_var = tk.StringVar()
        self.reference_note_var = tk.StringVar()
        self.available_stock_var = tk.StringVar(value="Available Stock: 0")

        self.build_interface()
        self.load_dropdowns()
        self.load_transactions()
        self.update_form_state()

    def build_interface(self) -> None:
        ttk.Label(
            self.window,
            text="Stock Management",
            font=("Arial", 20, "bold"),
        ).pack(pady=(18, 5))

        ttk.Label(
            self.window,
            text="ZAIN UL ABIDEEN - FA21-BSSE-177",
            font=("Arial", 9),
        ).pack(pady=(0, 12))

        form_frame = ttk.LabelFrame(
            self.window,
            text="Stock Transaction",
            padding=15,
        )
        form_frame.pack(
            fill="x",
            padx=25,
            pady=10,
        )

        ttk.Label(
            form_frame,
            text="Product",
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=5,
            pady=6,
        )

        self.product_combo = ttk.Combobox(
            form_frame,
            textvariable=self.product_var,
            state="readonly",
        )
        self.product_combo.grid(
            row=0,
            column=1,
            sticky="ew",
            padx=5,
            pady=6,
        )
        self.product_combo.bind(
            "<<ComboboxSelected>>",
            self.on_product_selected,
        )

        ttk.Label(
            form_frame,
            textvariable=self.available_stock_var,
            font=("Arial", 10, "bold"),
        ).grid(
            row=0,
            column=2,
            columnspan=2,
            sticky="w",
            padx=5,
            pady=6,
        )

        ttk.Label(
            form_frame,
            text="Transaction Type",
        ).grid(
            row=1,
            column=0,
            sticky="w",
            padx=5,
            pady=6,
        )

        self.transaction_type_combo = ttk.Combobox(
            form_frame,
            textvariable=self.transaction_type_var,
            values=list(self.TRANSACTION_LABELS.keys()),
            state="readonly",
        )
        self.transaction_type_combo.grid(
            row=1,
            column=1,
            sticky="ew",
            padx=5,
            pady=6,
        )
        self.transaction_type_combo.bind(
            "<<ComboboxSelected>>",
            self.on_transaction_type_selected,
        )

        ttk.Label(
            form_frame,
            text="Supplier",
        ).grid(
            row=1,
            column=2,
            sticky="w",
            padx=5,
            pady=6,
        )

        self.supplier_combo = ttk.Combobox(
            form_frame,
            textvariable=self.supplier_var,
            state="readonly",
        )
        self.supplier_combo.grid(
            row=1,
            column=3,
            sticky="ew",
            padx=5,
            pady=6,
        )

        ttk.Label(
            form_frame,
            text="Quantity",
        ).grid(
            row=2,
            column=0,
            sticky="w",
            padx=5,
            pady=6,
        )

        ttk.Entry(
            form_frame,
            textvariable=self.quantity_var,
        ).grid(
            row=2,
            column=1,
            sticky="ew",
            padx=5,
            pady=6,
        )

        ttk.Label(
            form_frame,
            text="Unit Cost",
        ).grid(
            row=2,
            column=2,
            sticky="w",
            padx=5,
            pady=6,
        )

        self.unit_cost_entry = ttk.Entry(
            form_frame,
            textvariable=self.unit_cost_var,
        )
        self.unit_cost_entry.grid(
            row=2,
            column=3,
            sticky="ew",
            padx=5,
            pady=6,
        )

        ttk.Label(
            form_frame,
            text="Reference Note",
        ).grid(
            row=3,
            column=0,
            sticky="w",
            padx=5,
            pady=6,
        )

        ttk.Entry(
            form_frame,
            textvariable=self.reference_note_var,
        ).grid(
            row=3,
            column=1,
            columnspan=3,
            sticky="ew",
            padx=5,
            pady=6,
        )

        button_frame = ttk.Frame(form_frame)
        button_frame.grid(
            row=4,
            column=0,
            columnspan=4,
            pady=(10, 0),
        )

        ttk.Button(
            button_frame,
            text="Save Transaction",
            command=self.save_transaction,
        ).grid(
            row=0,
            column=0,
            padx=5,
        )

        ttk.Button(
            button_frame,
            text="Clear",
            command=self.clear_form,
        ).grid(
            row=0,
            column=1,
            padx=5,
        )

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
            "product",
            "sku",
            "type",
            "quantity",
            "supplier",
            "unit_cost",
            "reference",
            "created_by",
            "created_at",
        )

        self.transaction_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
        )

        headings = {
            "id": "ID",
            "product": "Product",
            "sku": "SKU",
            "type": "Type",
            "quantity": "Quantity",
            "supplier": "Supplier",
            "unit_cost": "Unit Cost",
            "reference": "Reference",
            "created_by": "Created By",
            "created_at": "Created At",
        }

        for column, heading in headings.items():
            self.transaction_table.heading(
                column,
                text=heading,
            )

        widths = {
            "id": 50,
            "product": 160,
            "sku": 100,
            "type": 100,
            "quantity": 80,
            "supplier": 140,
            "unit_cost": 90,
            "reference": 180,
            "created_by": 130,
            "created_at": 140,
        }

        for column, width in widths.items():
            self.transaction_table.column(
                column,
                width=width,
                anchor="center"
                if column in {
                    "id",
                    "type",
                    "quantity",
                    "unit_cost",
                    "created_at",
                }
                else "w",
            )

        vertical_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.transaction_table.yview,
        )

        horizontal_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="horizontal",
            command=self.transaction_table.xview,
        )

        self.transaction_table.configure(
            yscrollcommand=vertical_scrollbar.set,
            xscrollcommand=horizontal_scrollbar.set,
        )

        self.transaction_table.grid(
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

    def load_dropdowns(self) -> None:
        try:
            products = StockService.get_active_products()
            suppliers = StockService.get_active_suppliers()

            self.product_map.clear()
            self.product_details.clear()

            for product in products:
                label = f"{product['name']} ({product['sku']})"

                self.product_map[label] = product["id"]
                self.product_details[product["id"]] = product

            self.supplier_map = {
                supplier["name"]: supplier["id"]
                for supplier in suppliers
            }

            self.product_combo["values"] = list(
                self.product_map.keys()
            )

            self.supplier_combo["values"] = [
                "No Supplier",
                *self.supplier_map.keys(),
            ]

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to load products or suppliers:\n{error}",
                parent=self.window,
            )

    def load_transactions(self) -> None:
        for item in self.transaction_table.get_children():
            self.transaction_table.delete(item)

        try:
            transactions = StockService.get_all_transactions()

            type_labels = {
                "stock_in": "Stock In",
                "stock_out": "Stock Out",
                "adjustment": "Adjustment",
            }

            for transaction in transactions:
                created_at = transaction["created_at"]

                self.transaction_table.insert(
                    "",
                    "end",
                    values=(
                        transaction["id"],
                        transaction["product_name"],
                        transaction["sku"],
                        type_labels.get(
                            transaction["transaction_type"],
                            transaction["transaction_type"],
                        ),
                        transaction["quantity"],
                        transaction["supplier_name"] or "",
                        transaction["unit_cost"] or "",
                        transaction["reference_note"] or "",
                        transaction["created_by_name"],
                        created_at.strftime("%Y-%m-%d %H:%M")
                        if created_at
                        else "",
                    ),
                )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to load stock transactions:\n{error}",
                parent=self.window,
            )

    def get_product_id(self) -> int:
        product_label = self.product_var.get()

        if product_label not in self.product_map:
            raise ValueError("Please select a product.")

        return self.product_map[product_label]

    def get_supplier_id(self) -> int | None:
        supplier_name = self.supplier_var.get()

        if supplier_name in ("", "No Supplier"):
            return None

        if supplier_name not in self.supplier_map:
            raise ValueError("Please select a valid supplier.")

        return self.supplier_map[supplier_name]

    def save_transaction(self) -> None:
        try:
            transaction_label = self.transaction_type_var.get()
            transaction_type = self.TRANSACTION_LABELS.get(
                transaction_label,
                "",
            )

            StockService.create_transaction(
                product_id=self.get_product_id(),
                supplier_id=self.get_supplier_id(),
                transaction_type=transaction_type,
                quantity=self.quantity_var.get(),
                unit_cost=self.unit_cost_var.get(),
                reference_note=self.reference_note_var.get(),
                created_by=self.user["id"],
            )

            messagebox.showinfo(
                "Success",
                "Stock transaction saved successfully.",
                parent=self.window,
            )

            self.clear_form()
            self.load_dropdowns()
            self.load_transactions()

        except ValueError as error:
            messagebox.showwarning(
                "Validation Error",
                str(error),
                parent=self.window,
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to save stock transaction:\n{error}",
                parent=self.window,
            )

    def on_product_selected(
        self,
        event: tk.Event,
    ) -> None:
        try:
            product_id = self.get_product_id()
            product = self.product_details[product_id]

            self.available_stock_var.set(
                f"Available Stock: {product['quantity']}"
            )

            if (
                self.transaction_type_var.get() == "Stock In"
                and not self.unit_cost_var.get()
            ):
                self.unit_cost_var.set(
                    str(product["purchase_price"])
                )

        except ValueError:
            self.available_stock_var.set(
                "Available Stock: 0"
            )

    def on_transaction_type_selected(
        self,
        event: tk.Event,
    ) -> None:
        self.update_form_state()
        self.on_product_selected(event)

    def update_form_state(self) -> None:
        transaction_type = self.transaction_type_var.get()

        if transaction_type == "Stock Out":
            self.supplier_var.set("No Supplier")
            self.supplier_combo.configure(
                state="disabled"
            )

            self.unit_cost_var.set("")
            self.unit_cost_entry.configure(
                state="disabled"
            )

        else:
            self.supplier_combo.configure(
                state="readonly"
            )
            self.unit_cost_entry.configure(
                state="normal"
            )

    def clear_form(self) -> None:
        self.product_var.set("")
        self.supplier_var.set("No Supplier")
        self.transaction_type_var.set("Stock In")
        self.quantity_var.set("")
        self.unit_cost_var.set("")
        self.reference_note_var.set("")
        self.available_stock_var.set(
            "Available Stock: 0"
        )

        self.update_form_state()