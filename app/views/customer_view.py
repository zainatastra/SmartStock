import tkinter as tk
from tkinter import messagebox, ttk

from app.services.customer_service import CustomerService


class CustomerView:
    def __init__(self, root: tk.Tk) -> None:
        self.window = tk.Toplevel(root)
        self.window.title("SmartStock - Customer Management")
        self.window.geometry("1000x620")
        self.window.minsize(880, 550)

        self.selected_customer_id: int | None = None

        self.name_var = tk.StringVar()
        self.phone_var = tk.StringVar()
        self.email_var = tk.StringVar()
        self.address_var = tk.StringVar()
        self.is_active_var = tk.BooleanVar(value=True)

        self.build_interface()
        self.load_customers()

    def build_interface(self) -> None:
        title_label = ttk.Label(
            self.window,
            text="Customer Management",
            font=("Arial", 20, "bold"),
        )
        title_label.pack(pady=(18, 5))

        student_label = ttk.Label(
            self.window,
            text="ZAIN UL ABIDEEN - FA21-BSSE-177",
            font=("Arial", 9),
        )
        student_label.pack(pady=(0, 12))

        form_frame = ttk.LabelFrame(
            self.window,
            text="Customer Details",
            padding=15,
        )
        form_frame.pack(
            fill="x",
            padx=25,
            pady=10,
        )

        ttk.Label(
            form_frame,
            text="Customer Name",
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=5,
            pady=6,
        )

        self.name_entry = ttk.Entry(
            form_frame,
            textvariable=self.name_var,
        )
        self.name_entry.grid(
            row=0,
            column=1,
            sticky="ew",
            padx=5,
            pady=6,
        )

        ttk.Label(
            form_frame,
            text="Phone",
        ).grid(
            row=0,
            column=2,
            sticky="w",
            padx=5,
            pady=6,
        )

        ttk.Entry(
            form_frame,
            textvariable=self.phone_var,
        ).grid(
            row=0,
            column=3,
            sticky="ew",
            padx=5,
            pady=6,
        )

        ttk.Label(
            form_frame,
            text="Email",
        ).grid(
            row=1,
            column=0,
            sticky="w",
            padx=5,
            pady=6,
        )

        ttk.Entry(
            form_frame,
            textvariable=self.email_var,
        ).grid(
            row=1,
            column=1,
            sticky="ew",
            padx=5,
            pady=6,
        )

        ttk.Label(
            form_frame,
            text="Address",
        ).grid(
            row=1,
            column=2,
            sticky="w",
            padx=5,
            pady=6,
        )

        ttk.Entry(
            form_frame,
            textvariable=self.address_var,
        ).grid(
            row=1,
            column=3,
            sticky="ew",
            padx=5,
            pady=6,
        )

        ttk.Checkbutton(
            form_frame,
            text="Active Customer",
            variable=self.is_active_var,
        ).grid(
            row=2,
            column=0,
            columnspan=2,
            sticky="w",
            padx=5,
            pady=8,
        )

        button_frame = ttk.Frame(form_frame)
        button_frame.grid(
            row=3,
            column=0,
            columnspan=4,
            pady=(10, 0),
        )

        ttk.Button(
            button_frame,
            text="Add",
            command=self.add_customer,
        ).grid(row=0, column=0, padx=5)

        ttk.Button(
            button_frame,
            text="Update",
            command=self.update_customer,
        ).grid(row=0, column=1, padx=5)

        ttk.Button(
            button_frame,
            text="Delete",
            command=self.delete_customer,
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
            "phone",
            "email",
            "address",
            "status",
        )

        self.customer_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse",
        )

        headings = {
            "id": "ID",
            "name": "Customer Name",
            "phone": "Phone",
            "email": "Email",
            "address": "Address",
            "status": "Status",
        }

        for column, heading in headings.items():
            self.customer_table.heading(
                column,
                text=heading,
            )

        self.customer_table.column(
            "id",
            width=50,
            anchor="center",
        )
        self.customer_table.column(
            "name",
            width=180,
        )
        self.customer_table.column(
            "phone",
            width=130,
        )
        self.customer_table.column(
            "email",
            width=190,
        )
        self.customer_table.column(
            "address",
            width=260,
        )
        self.customer_table.column(
            "status",
            width=80,
            anchor="center",
        )

        vertical_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.customer_table.yview,
        )

        horizontal_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="horizontal",
            command=self.customer_table.xview,
        )

        self.customer_table.configure(
            yscrollcommand=vertical_scrollbar.set,
            xscrollcommand=horizontal_scrollbar.set,
        )

        self.customer_table.grid(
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

        self.customer_table.bind(
            "<<TreeviewSelect>>",
            self.on_customer_selected,
        )

    def load_customers(self) -> None:
        for item in self.customer_table.get_children():
            self.customer_table.delete(item)

        try:
            customers = CustomerService.get_all()

            for customer in customers:
                status = (
                    "Active"
                    if customer["is_active"]
                    else "Inactive"
                )

                self.customer_table.insert(
                    "",
                    "end",
                    values=(
                        customer["id"],
                        customer["name"],
                        customer["phone"] or "",
                        customer["email"] or "",
                        customer["address"] or "",
                        status,
                    ),
                )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to load customers:\n{error}",
                parent=self.window,
            )

    def add_customer(self) -> None:
        try:
            CustomerService.create(
                name=self.name_var.get(),
                phone=self.phone_var.get(),
                email=self.email_var.get(),
                address=self.address_var.get(),
                is_active=self.is_active_var.get(),
            )

            messagebox.showinfo(
                "Success",
                "Customer added successfully.",
                parent=self.window,
            )

            self.clear_form()
            self.load_customers()

        except ValueError as error:
            messagebox.showwarning(
                "Validation Error",
                str(error),
                parent=self.window,
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to add customer:\n{error}",
                parent=self.window,
            )

    def update_customer(self) -> None:
        if self.selected_customer_id is None:
            messagebox.showwarning(
                "Selection Required",
                "Please select a customer to update.",
                parent=self.window,
            )
            return

        try:
            CustomerService.update(
                customer_id=self.selected_customer_id,
                name=self.name_var.get(),
                phone=self.phone_var.get(),
                email=self.email_var.get(),
                address=self.address_var.get(),
                is_active=self.is_active_var.get(),
            )

            messagebox.showinfo(
                "Success",
                "Customer updated successfully.",
                parent=self.window,
            )

            self.clear_form()
            self.load_customers()

        except ValueError as error:
            messagebox.showwarning(
                "Validation Error",
                str(error),
                parent=self.window,
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to update customer:\n{error}",
                parent=self.window,
            )

    def delete_customer(self) -> None:
        if self.selected_customer_id is None:
            messagebox.showwarning(
                "Selection Required",
                "Please select a customer to delete.",
                parent=self.window,
            )
            return

        confirmed = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this customer?",
            parent=self.window,
        )

        if not confirmed:
            return

        try:
            CustomerService.delete(
                self.selected_customer_id,
            )

            messagebox.showinfo(
                "Success",
                "Customer deleted successfully.",
                parent=self.window,
            )

            self.clear_form()
            self.load_customers()

        except ValueError as error:
            messagebox.showwarning(
                "Cannot Delete",
                str(error),
                parent=self.window,
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to delete customer:\n{error}",
                parent=self.window,
            )

    def on_customer_selected(
        self,
        event: tk.Event,
    ) -> None:
        selected_items = self.customer_table.selection()

        if not selected_items:
            return

        values = self.customer_table.item(
            selected_items[0],
            "values",
        )

        self.selected_customer_id = int(values[0])
        self.name_var.set(values[1])
        self.phone_var.set(values[2])
        self.email_var.set(values[3])
        self.address_var.set(values[4])
        self.is_active_var.set(values[5] == "Active")

    def clear_form(self) -> None:
        self.selected_customer_id = None

        self.name_var.set("")
        self.phone_var.set("")
        self.email_var.set("")
        self.address_var.set("")
        self.is_active_var.set(True)

        for selected_item in self.customer_table.selection():
            self.customer_table.selection_remove(
                selected_item
            )

        self.name_entry.focus()