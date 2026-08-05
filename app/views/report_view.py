import tkinter as tk
from tkinter import messagebox, ttk

from app.services.report_service import ReportService


class ReportView:
    def __init__(self, root: tk.Tk) -> None:
        self.window = tk.Toplevel(root)
        self.window.title("SmartStock - Reports")
        self.window.geometry("1250x720")
        self.window.minsize(1050, 620)

        self.summary_vars = {
            "total_products": tk.StringVar(value="0"),
            "total_stock_units": tk.StringVar(value="0"),
            "stock_value": tk.StringVar(value="0.00"),
            "low_stock_products": tk.StringVar(value="0"),
            "total_sales": tk.StringVar(value="0"),
            "total_revenue": tk.StringVar(value="0.00"),
            "total_received": tk.StringVar(value="0.00"),
            "total_outstanding": tk.StringVar(value="0.00"),
        }

        self.build_interface()
        self.refresh_reports()

    def build_interface(self) -> None:
        ttk.Label(
            self.window,
            text="SmartStock Reports",
            font=("Arial", 20, "bold"),
        ).pack(pady=(15, 4))

        ttk.Label(
            self.window,
            text="ZAIN UL ABIDEEN - FA21-BSSE-177",
            font=("Arial", 9),
        ).pack(pady=(0, 10))

        summary_frame = ttk.LabelFrame(
            self.window,
            text="Business Summary",
            padding=12,
        )
        summary_frame.pack(
            fill="x",
            padx=20,
            pady=8,
        )

        summary_items = [
            ("Total Products", "total_products"),
            ("Stock Units", "total_stock_units"),
            ("Stock Value", "stock_value"),
            ("Low Stock Products", "low_stock_products"),
            ("Total Sales", "total_sales"),
            ("Revenue", "total_revenue"),
            ("Received", "total_received"),
            ("Outstanding", "total_outstanding"),
        ]

        for index, (label_text, variable_name) in enumerate(
            summary_items
        ):
            card = ttk.LabelFrame(
                summary_frame,
                text=label_text,
                padding=10,
            )
            card.grid(
                row=index // 4,
                column=index % 4,
                sticky="nsew",
                padx=5,
                pady=5,
            )

            ttk.Label(
                card,
                textvariable=self.summary_vars[variable_name],
                font=("Arial", 14, "bold"),
            ).pack()

        for column in range(4):
            summary_frame.columnconfigure(
                column,
                weight=1,
            )

        ttk.Button(
            self.window,
            text="Refresh Reports",
            command=self.refresh_reports,
        ).pack(pady=5)

        notebook = ttk.Notebook(self.window)
        notebook.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(5, 20),
        )

        low_stock_tab = ttk.Frame(notebook)
        stock_report_tab = ttk.Frame(notebook)
        sales_report_tab = ttk.Frame(notebook)

        notebook.add(
            low_stock_tab,
            text="Low Stock",
        )
        notebook.add(
            stock_report_tab,
            text="Stock Report",
        )
        notebook.add(
            sales_report_tab,
            text="Sales Report",
        )

        self.low_stock_table = self.create_table(
            low_stock_tab,
            columns=(
                "id",
                "name",
                "sku",
                "category",
                "quantity",
                "reorder_level",
            ),
            headings={
                "id": "ID",
                "name": "Product",
                "sku": "SKU",
                "category": "Category",
                "quantity": "Quantity",
                "reorder_level": "Reorder Level",
            },
            widths={
                "id": 60,
                "name": 220,
                "sku": 130,
                "category": 180,
                "quantity": 100,
                "reorder_level": 120,
            },
        )

        self.stock_report_table = self.create_table(
            stock_report_tab,
            columns=(
                "id",
                "name",
                "sku",
                "category",
                "supplier",
                "purchase_price",
                "sale_price",
                "quantity",
                "reorder_level",
                "stock_value",
            ),
            headings={
                "id": "ID",
                "name": "Product",
                "sku": "SKU",
                "category": "Category",
                "supplier": "Supplier",
                "purchase_price": "Purchase Price",
                "sale_price": "Sale Price",
                "quantity": "Quantity",
                "reorder_level": "Reorder Level",
                "stock_value": "Stock Value",
            },
            widths={
                "id": 50,
                "name": 170,
                "sku": 100,
                "category": 120,
                "supplier": 140,
                "purchase_price": 100,
                "sale_price": 100,
                "quantity": 80,
                "reorder_level": 100,
                "stock_value": 110,
            },
        )

        self.sales_report_table = self.create_table(
            sales_report_tab,
            columns=(
                "id",
                "invoice",
                "customer",
                "subtotal",
                "discount",
                "grand_total",
                "amount_paid",
                "outstanding",
                "payment_method",
                "created_at",
            ),
            headings={
                "id": "ID",
                "invoice": "Invoice",
                "customer": "Customer",
                "subtotal": "Subtotal",
                "discount": "Discount",
                "grand_total": "Grand Total",
                "amount_paid": "Paid",
                "outstanding": "Outstanding",
                "payment_method": "Payment Method",
                "created_at": "Created At",
            },
            widths={
                "id": 50,
                "invoice": 180,
                "customer": 160,
                "subtotal": 90,
                "discount": 80,
                "grand_total": 100,
                "amount_paid": 90,
                "outstanding": 100,
                "payment_method": 120,
                "created_at": 150,
            },
        )

    def create_table(
        self,
        parent: ttk.Frame,
        columns: tuple,
        headings: dict,
        widths: dict,
    ) -> ttk.Treeview:
        table_frame = ttk.Frame(parent)
        table_frame.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10,
        )

        table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
        )

        for column in columns:
            table.heading(
                column,
                text=headings[column],
            )

            table.column(
                column,
                width=widths[column],
                anchor="center",
            )

        vertical_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=table.yview,
        )

        horizontal_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="horizontal",
            command=table.xview,
        )

        table.configure(
            yscrollcommand=vertical_scrollbar.set,
            xscrollcommand=horizontal_scrollbar.set,
        )

        table.grid(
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

        return table

    def refresh_reports(self) -> None:
        try:
            self.load_summary()
            self.load_low_stock_report()
            self.load_stock_report()
            self.load_sales_report()

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to load reports:\n{error}",
                parent=self.window,
            )

    def load_summary(self) -> None:
        summary = ReportService.get_summary()

        self.summary_vars["total_products"].set(
            str(summary["total_products"])
        )
        self.summary_vars["total_stock_units"].set(
            str(summary["total_stock_units"])
        )
        self.summary_vars["stock_value"].set(
            f"{summary['stock_value']:.2f}"
        )
        self.summary_vars["low_stock_products"].set(
            str(summary["low_stock_products"])
        )
        self.summary_vars["total_sales"].set(
            str(summary["total_sales"])
        )
        self.summary_vars["total_revenue"].set(
            f"{summary['total_revenue']:.2f}"
        )
        self.summary_vars["total_received"].set(
            f"{summary['total_received']:.2f}"
        )
        self.summary_vars["total_outstanding"].set(
            f"{summary['total_outstanding']:.2f}"
        )

    def load_low_stock_report(self) -> None:
        self.clear_table(self.low_stock_table)

        products = ReportService.get_low_stock_products()

        for product in products:
            self.low_stock_table.insert(
                "",
                "end",
                values=(
                    product["id"],
                    product["name"],
                    product["sku"],
                    product["category_name"],
                    product["quantity"],
                    product["reorder_level"],
                ),
            )

    def load_stock_report(self) -> None:
        self.clear_table(self.stock_report_table)

        products = ReportService.get_stock_report()

        for product in products:
            self.stock_report_table.insert(
                "",
                "end",
                values=(
                    product["id"],
                    product["name"],
                    product["sku"],
                    product["category_name"],
                    product["supplier_name"],
                    product["purchase_price"],
                    product["sale_price"],
                    product["quantity"],
                    product["reorder_level"],
                    product["stock_value"],
                ),
            )

    def load_sales_report(self) -> None:
        self.clear_table(self.sales_report_table)

        sales = ReportService.get_sales_report()

        for sale in sales:
            created_at = sale["created_at"]

            self.sales_report_table.insert(
                "",
                "end",
                values=(
                    sale["id"],
                    sale["invoice_number"],
                    sale["customer_name"],
                    sale["subtotal"],
                    sale["discount"],
                    sale["grand_total"],
                    sale["amount_paid"],
                    sale["outstanding"],
                    sale["payment_method"]
                    .replace("_", " ")
                    .title(),
                    created_at.strftime("%Y-%m-%d %H:%M")
                    if created_at
                    else "",
                ),
            )

    @staticmethod
    def clear_table(table: ttk.Treeview) -> None:
        for item in table.get_children():
            table.delete(item)