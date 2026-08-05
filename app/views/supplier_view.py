import tkinter as tk
from tkinter import messagebox, ttk

from app.services.supplier_service import SupplierService


class SupplierView:
    def __init__(self, root: tk.Tk) -> None:
        self.window = tk.Toplevel(root)
        self.window.title("SmartStock - Supplier Management")
        self.window.geometry("1050x650")
        self.window.minsize(900, 580)

        self.selected_supplier_id: int | None = None

        self.name_var = tk.StringVar()
        self.contact_person_var = tk.StringVar()
        self.phone_var = tk.StringVar()
        self.email_var = tk.StringVar()
        self.address_var = tk.StringVar()
        self.is_active_var = tk.BooleanVar(value=True)

        self.build_interface()
        self.load_suppliers()

    def build_interface(self) -> None:
        title_label = ttk.Label(
            self.window,
            text="Supplier Management",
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
            text="Supplier Details",
            padding=15,
        )
        form_frame.pack(
            fill="x",
            padx=25,
            pady=10,
        )

        ttk.Label(
            form_frame,
            text="Supplier Name",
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
            text="Contact Person",
        ).grid(
            row=0,
            column=2,
            sticky="w",
            padx=5,
            pady=6,
        )

        ttk.Entry(
            form_frame,
            textvariable=self.contact_person_var,
        ).grid(
            row=0,
            column=3,
            sticky="ew",
            padx=5,
            pady=6,
        )

        ttk.Label(
            form_frame,
            text="Phone",
        ).grid(
            row=1,
            column=0,
            sticky="w",
            padx=5,
            pady=6,
        )

        ttk.Entry(
            form_frame,
            textvariable=self.phone_var,
        ).grid(
            row=1,
            column=1,
            sticky="ew",
            padx=5,
            pady=6,
        )

        ttk.Label(
            form_frame,
            text="Email",
        ).grid(
            row=1,
            column=2,
            sticky="w",
            padx=5,
            pady=6,
        )

        ttk.Entry(
            form_frame,
            textvariable=self.email_var,
        ).grid(
            row=1,
            column=3,
            sticky="ew",
            padx=5,
            pady=6,
        )

        ttk.Label(
            form_frame,
            text="Address",
        ).grid(
            row=2,
            column=0,
            sticky="w",
            padx=5,
            pady=6,
        )

        ttk.Entry(
            form_frame,
            textvariable=self.address_var,
        ).grid(
            row=2,
            column=1,
            columnspan=3,
            sticky="ew",
            padx=5,
            pady=6,
        )

        ttk.Checkbutton(
            form_frame,
            text="Active Supplier",
            variable=self.is_active_var,
        ).grid(
            row=3,
            column=0,
            columnspan=2,
            sticky="w",
            padx=5,
            pady=8,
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
            text="Add",
            command=self.add_supplier,
        ).grid(row=0, column=0, padx=5)

        ttk.Button(
            button_frame,
            text="Update",
            command=self.update_supplier,
        ).grid(row=0, column=1, padx=5)

        ttk.Button(
            button_frame,
            text="Delete",
            command=self.delete_supplier,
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
            "contact_person",
            "phone",
            "email",
            "address",
            "status",
        )

        self.supplier_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse",
        )

        headings = {
            "id": "ID",
            "name": "Supplier Name",
            "contact_person": "Contact Person",
            "phone": "Phone",
            "email": "Email",
            "address": "Address",
            "status": "Status",
        }

        for column, heading in headings.items():
            self.supplier_table.heading(
                column,
                text=heading,
            )

        self.supplier_table.column(
            "id",
            width=50,
            anchor="center",
        )
        self.supplier_table.column(
            "name",
            width=160,
        )
        self.supplier_table.column(
            "contact_person",
            width=140,
        )
        self.supplier_table.column(
            "phone",
            width=110,
        )
        self.supplier_table.column(
            "email",
            width=170,
        )
        self.supplier_table.column(
            "address",
            width=220,
        )
        self.supplier_table.column(
            "status",
            width=80,
            anchor="center",
        )

        vertical_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.supplier_table.yview,
        )

        horizontal_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="horizontal",
            command=self.supplier_table.xview,
        )

        self.supplier_table.configure(
            yscrollcommand=vertical_scrollbar.set,
            xscrollcommand=horizontal_scrollbar.set,
        )

        self.supplier_table.grid(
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

        self.supplier_table.bind(
            "<<TreeviewSelect>>",
            self.on_supplier_selected,
        )

    def load_suppliers(self) -> None:
        for item in self.supplier_table.get_children():
            self.supplier_table.delete(item)

        try:
            suppliers = SupplierService.get_all()

            for supplier in suppliers:
                status = (
                    "Active"
                    if supplier["is_active"]
                    else "Inactive"
                )

                self.supplier_table.insert(
                    "",
                    "end",
                    values=(
                        supplier["id"],
                        supplier["name"],
                        supplier["contact_person"] or "",
                        supplier["phone"] or "",
                        supplier["email"] or "",
                        supplier["address"] or "",
                        status,
                    ),
                )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to load suppliers:\n{error}",
                parent=self.window,
            )

    def add_supplier(self) -> None:
        try:
            SupplierService.create(
                name=self.name_var.get(),
                contact_person=self.contact_person_var.get(),
                phone=self.phone_var.get(),
                email=self.email_var.get(),
                address=self.address_var.get(),
                is_active=self.is_active_var.get(),
            )

            messagebox.showinfo(
                "Success",
                "Supplier added successfully.",
                parent=self.window,
            )

            self.clear_form()
            self.load_suppliers()

        except ValueError as error:
            messagebox.showwarning(
                "Validation Error",
                str(error),
                parent=self.window,
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to add supplier:\n{error}",
                parent=self.window,
            )

    def update_supplier(self) -> None:
        if self.selected_supplier_id is None:
            messagebox.showwarning(
                "Selection Required",
                "Please select a supplier to update.",
                parent=self.window,
            )
            return

        try:
            SupplierService.update(
                supplier_id=self.selected_supplier_id,
                name=self.name_var.get(),
                contact_person=self.contact_person_var.get(),
                phone=self.phone_var.get(),
                email=self.email_var.get(),
                address=self.address_var.get(),
                is_active=self.is_active_var.get(),
            )

            messagebox.showinfo(
                "Success",
                "Supplier updated successfully.",
                parent=self.window,
            )

            self.clear_form()
            self.load_suppliers()

        except ValueError as error:
            messagebox.showwarning(
                "Validation Error",
                str(error),
                parent=self.window,
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to update supplier:\n{error}",
                parent=self.window,
            )

    def delete_supplier(self) -> None:
        if self.selected_supplier_id is None:
            messagebox.showwarning(
                "Selection Required",
                "Please select a supplier to delete.",
                parent=self.window,
            )
            return

        confirmed = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this supplier?",
            parent=self.window,
        )

        if not confirmed:
            return

        try:
            SupplierService.delete(
                self.selected_supplier_id,
            )

            messagebox.showinfo(
                "Success",
                "Supplier deleted successfully.",
                parent=self.window,
            )

            self.clear_form()
            self.load_suppliers()

        except ValueError as error:
            messagebox.showwarning(
                "Cannot Delete",
                str(error),
                parent=self.window,
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to delete supplier:\n{error}",
                parent=self.window,
            )

    def on_supplier_selected(
        self,
        event: tk.Event,
    ) -> None:
        selected_items = self.supplier_table.selection()

        if not selected_items:
            return

        values = self.supplier_table.item(
            selected_items[0],
            "values",
        )

        self.selected_supplier_id = int(values[0])
        self.name_var.set(values[1])
        self.contact_person_var.set(values[2])
        self.phone_var.set(values[3])
        self.email_var.set(values[4])
        self.address_var.set(values[5])
        self.is_active_var.set(values[6] == "Active")

    def clear_form(self) -> None:
        self.selected_supplier_id = None

        self.name_var.set("")
        self.contact_person_var.set("")
        self.phone_var.set("")
        self.email_var.set("")
        self.address_var.set("")
        self.is_active_var.set(True)

        for selected_item in self.supplier_table.selection():
            self.supplier_table.selection_remove(
                selected_item
            )

        self.name_entry.focus()