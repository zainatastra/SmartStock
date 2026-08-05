import tkinter as tk
from tkinter import messagebox, ttk


class DashboardView:
    ADMIN_ONLY_MODULES = {
        "Reports",
        "User Management",
    }

    def __init__(
        self,
        root: tk.Tk,
        user: dict,
    ) -> None:
        self.root = root
        self.user = user

        self.root.title(
            "SmartStock – Inventory and Sales Management System"
        )
        self.root.geometry("1100x700")
        self.root.minsize(900, 600)

        self.frame = ttk.Frame(
            root,
            padding=30,
        )
        self.frame.pack(
            fill="both",
            expand=True,
        )

        title_label = ttk.Label(
            self.frame,
            text="SmartStock Dashboard",
            font=("Arial", 24, "bold"),
        )
        title_label.pack(
            pady=(20, 8),
        )

        welcome_label = ttk.Label(
            self.frame,
            text=f"Welcome, {user['full_name']}",
            font=("Arial", 13),
        )
        welcome_label.pack()

        role_label = ttk.Label(
            self.frame,
            text=f"Role: {user['role'].title()}",
            font=("Arial", 11),
        )
        role_label.pack(
            pady=(4, 25),
        )

        student_label = ttk.Label(
            self.frame,
            text="ZAIN UL ABIDEEN - FA21-BSSE-177",
            font=("Arial", 9),
        )
        student_label.pack(
            pady=(0, 25),
        )

        menu_frame = ttk.Frame(
            self.frame,
        )
        menu_frame.pack()

        modules = [
            "Products",
            "Categories",
            "Suppliers",
            "Customers",
            "Stock Management",
            "Sales and Invoices",
        ]

        if self.is_admin():
            modules.extend(
                [
                    "Reports",
                    "User Management",
                ]
            )

        for index, module_name in enumerate(modules):
            button = ttk.Button(
                menu_frame,
                text=module_name,
                width=24,
                command=lambda name=module_name: self.open_module(
                    name
                ),
            )

            button.grid(
                row=index // 2,
                column=index % 2,
                padx=10,
                pady=10,
                ipadx=10,
                ipady=8,
            )

        logout_button = ttk.Button(
            self.frame,
            text="Logout",
            command=self.logout,
        )
        logout_button.pack(
            pady=30,
        )

    def is_admin(self) -> bool:
        return self.user.get("role") == "admin"

    def open_module(
        self,
        module_name: str,
    ) -> None:
        if (
            module_name in self.ADMIN_ONLY_MODULES
            and not self.is_admin()
        ):
            messagebox.showwarning(
                "Access Denied",
                "Only administrators can access this module.",
                parent=self.root,
            )
            return

        if module_name == "Products":
            from app.views.product_view import ProductView

            ProductView(
                self.root
            )
            return

        if module_name == "Categories":
            from app.views.category_view import CategoryView

            CategoryView(
                self.root
            )
            return

        if module_name == "Suppliers":
            from app.views.supplier_view import SupplierView

            SupplierView(
                self.root
            )
            return

        if module_name == "Customers":
            from app.views.customer_view import CustomerView

            CustomerView(
                self.root
            )
            return

        if module_name == "Stock Management":
            from app.views.stock_view import StockView

            StockView(
                self.root,
                self.user,
            )
            return

        if module_name == "Sales and Invoices":
            from app.views.sale_view import SaleView

            SaleView(
                self.root,
                self.user,
            )
            return

        if module_name == "Reports":
            from app.views.report_view import ReportView

            ReportView(
                self.root
            )
            return

        if module_name == "User Management":
            from app.views.user_management_view import (
                UserManagementView,
            )

            UserManagementView(
                self.root,
                self.user,
            )
            return

        messagebox.showinfo(
            "Module Unavailable",
            f"The {module_name} module is not available.",
            parent=self.root,
        )

    def logout(self) -> None:
        self.frame.destroy()

        from app.views.login_view import LoginView

        LoginView(
            self.root,
            self.open_dashboard,
        )

    def open_dashboard(
        self,
        user: dict,
    ) -> None:
        DashboardView(
            self.root,
            user,
        )