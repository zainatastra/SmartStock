import tkinter as tk
from tkinter import messagebox, ttk

from app.services.user_management_service import (
    UserManagementService,
)


class UserManagementView:
    ROLE_LABELS = {
        "Admin": "admin",
        "Cashier": "cashier",
    }

    def __init__(
        self,
        root: tk.Tk,
        current_user: dict,
    ) -> None:
        self.window = tk.Toplevel(root)
        self.window.title("SmartStock - User Management")
        self.window.geometry("1050x680")
        self.window.minsize(900, 600)

        self.current_user = current_user
        self.selected_user_id: int | None = None

        self.full_name_var = tk.StringVar()
        self.username_var = tk.StringVar()
        self.password_var = tk.StringVar()
        self.confirm_password_var = tk.StringVar()
        self.role_var = tk.StringVar(value="Cashier")
        self.is_active_var = tk.BooleanVar(value=True)

        self.build_interface()
        self.load_users()

    def build_interface(self) -> None:
        ttk.Label(
            self.window,
            text="User Management",
            font=("Arial", 20, "bold"),
        ).pack(pady=(18, 5))

        ttk.Label(
            self.window,
            text="ZAIN UL ABIDEEN - FA21-BSSE-177",
            font=("Arial", 9),
        ).pack(pady=(0, 12))

        form_frame = ttk.LabelFrame(
            self.window,
            text="User Details",
            padding=15,
        )
        form_frame.pack(
            fill="x",
            padx=25,
            pady=10,
        )

        ttk.Label(
            form_frame,
            text="Full Name",
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=5,
            pady=6,
        )

        self.full_name_entry = ttk.Entry(
            form_frame,
            textvariable=self.full_name_var,
        )
        self.full_name_entry.grid(
            row=0,
            column=1,
            sticky="ew",
            padx=5,
            pady=6,
        )

        ttk.Label(
            form_frame,
            text="Username",
        ).grid(
            row=0,
            column=2,
            sticky="w",
            padx=5,
            pady=6,
        )

        ttk.Entry(
            form_frame,
            textvariable=self.username_var,
        ).grid(
            row=0,
            column=3,
            sticky="ew",
            padx=5,
            pady=6,
        )

        ttk.Label(
            form_frame,
            text="Password",
        ).grid(
            row=1,
            column=0,
            sticky="w",
            padx=5,
            pady=6,
        )

        ttk.Entry(
            form_frame,
            textvariable=self.password_var,
            show="*",
        ).grid(
            row=1,
            column=1,
            sticky="ew",
            padx=5,
            pady=6,
        )

        ttk.Label(
            form_frame,
            text="Confirm Password",
        ).grid(
            row=1,
            column=2,
            sticky="w",
            padx=5,
            pady=6,
        )

        ttk.Entry(
            form_frame,
            textvariable=self.confirm_password_var,
            show="*",
        ).grid(
            row=1,
            column=3,
            sticky="ew",
            padx=5,
            pady=6,
        )

        ttk.Label(
            form_frame,
            text="Role",
        ).grid(
            row=2,
            column=0,
            sticky="w",
            padx=5,
            pady=6,
        )

        ttk.Combobox(
            form_frame,
            textvariable=self.role_var,
            values=list(self.ROLE_LABELS.keys()),
            state="readonly",
        ).grid(
            row=2,
            column=1,
            sticky="ew",
            padx=5,
            pady=6,
        )

        ttk.Checkbutton(
            form_frame,
            text="Active User",
            variable=self.is_active_var,
        ).grid(
            row=2,
            column=2,
            columnspan=2,
            sticky="w",
            padx=5,
            pady=6,
        )

        button_frame = ttk.Frame(form_frame)
        button_frame.grid(
            row=3,
            column=0,
            columnspan=4,
            pady=(12, 0),
        )

        ttk.Button(
            button_frame,
            text="Add User",
            command=self.add_user,
        ).grid(
            row=0,
            column=0,
            padx=5,
        )

        ttk.Button(
            button_frame,
            text="Update User",
            command=self.update_user,
        ).grid(
            row=0,
            column=1,
            padx=5,
        )

        ttk.Button(
            button_frame,
            text="Change Password",
            command=self.change_password,
        ).grid(
            row=0,
            column=2,
            padx=5,
        )

        ttk.Button(
            button_frame,
            text="Delete User",
            command=self.delete_user,
        ).grid(
            row=0,
            column=3,
            padx=5,
        )

        ttk.Button(
            button_frame,
            text="Clear",
            command=self.clear_form,
        ).grid(
            row=0,
            column=4,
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
            "full_name",
            "username",
            "role",
            "status",
            "created_at",
        )

        self.user_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse",
        )

        headings = {
            "id": "ID",
            "full_name": "Full Name",
            "username": "Username",
            "role": "Role",
            "status": "Status",
            "created_at": "Created At",
        }

        for column, heading in headings.items():
            self.user_table.heading(
                column,
                text=heading,
            )

        widths = {
            "id": 60,
            "full_name": 220,
            "username": 170,
            "role": 100,
            "status": 100,
            "created_at": 160,
        }

        for column, width in widths.items():
            self.user_table.column(
                column,
                width=width,
                anchor="center"
                if column in {
                    "id",
                    "role",
                    "status",
                    "created_at",
                }
                else "w",
            )

        vertical_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.user_table.yview,
        )

        horizontal_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="horizontal",
            command=self.user_table.xview,
        )

        self.user_table.configure(
            yscrollcommand=vertical_scrollbar.set,
            xscrollcommand=horizontal_scrollbar.set,
        )

        self.user_table.grid(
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

        self.user_table.bind(
            "<<TreeviewSelect>>",
            self.on_user_selected,
        )

    def load_users(self) -> None:
        for item in self.user_table.get_children():
            self.user_table.delete(item)

        try:
            users = UserManagementService.get_all()

            for user in users:
                created_at = user["created_at"]

                self.user_table.insert(
                    "",
                    "end",
                    values=(
                        user["id"],
                        user["full_name"],
                        user["username"],
                        user["role"].title(),
                        "Active"
                        if user["is_active"]
                        else "Inactive",
                        created_at.strftime("%Y-%m-%d %H:%M")
                        if created_at
                        else "",
                    ),
                )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to load users:\n{error}",
                parent=self.window,
            )

    def add_user(self) -> None:
        try:
            UserManagementService.create(
                full_name=self.full_name_var.get(),
                username=self.username_var.get(),
                password=self.password_var.get(),
                confirm_password=self.confirm_password_var.get(),
                role=self.ROLE_LABELS.get(
                    self.role_var.get(),
                    "",
                ),
                is_active=self.is_active_var.get(),
            )

            messagebox.showinfo(
                "Success",
                "User added successfully.",
                parent=self.window,
            )

            self.clear_form()
            self.load_users()

        except ValueError as error:
            messagebox.showwarning(
                "Validation Error",
                str(error),
                parent=self.window,
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to add user:\n{error}",
                parent=self.window,
            )

    def update_user(self) -> None:
        if self.selected_user_id is None:
            messagebox.showwarning(
                "Selection Required",
                "Please select a user to update.",
                parent=self.window,
            )
            return

        try:
            UserManagementService.update(
                user_id=self.selected_user_id,
                current_user_id=self.current_user["id"],
                full_name=self.full_name_var.get(),
                username=self.username_var.get(),
                role=self.ROLE_LABELS.get(
                    self.role_var.get(),
                    "",
                ),
                is_active=self.is_active_var.get(),
            )

            messagebox.showinfo(
                "Success",
                "User updated successfully.",
                parent=self.window,
            )

            self.clear_form()
            self.load_users()

        except ValueError as error:
            messagebox.showwarning(
                "Validation Error",
                str(error),
                parent=self.window,
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to update user:\n{error}",
                parent=self.window,
            )

    def change_password(self) -> None:
        if self.selected_user_id is None:
            messagebox.showwarning(
                "Selection Required",
                "Please select a user first.",
                parent=self.window,
            )
            return

        try:
            UserManagementService.update_password(
                user_id=self.selected_user_id,
                password=self.password_var.get(),
                confirm_password=self.confirm_password_var.get(),
            )

            messagebox.showinfo(
                "Success",
                "Password changed successfully.",
                parent=self.window,
            )

            self.password_var.set("")
            self.confirm_password_var.set("")

        except ValueError as error:
            messagebox.showwarning(
                "Validation Error",
                str(error),
                parent=self.window,
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to change password:\n{error}",
                parent=self.window,
            )

    def delete_user(self) -> None:
        if self.selected_user_id is None:
            messagebox.showwarning(
                "Selection Required",
                "Please select a user to delete.",
                parent=self.window,
            )
            return

        confirmed = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this user?",
            parent=self.window,
        )

        if not confirmed:
            return

        try:
            UserManagementService.delete(
                user_id=self.selected_user_id,
                current_user_id=self.current_user["id"],
            )

            messagebox.showinfo(
                "Success",
                "User deleted successfully.",
                parent=self.window,
            )

            self.clear_form()
            self.load_users()

        except ValueError as error:
            messagebox.showwarning(
                "Cannot Delete",
                str(error),
                parent=self.window,
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to delete user:\n{error}",
                parent=self.window,
            )

    def on_user_selected(
        self,
        event: tk.Event,
    ) -> None:
        selected_items = self.user_table.selection()

        if not selected_items:
            return

        values = self.user_table.item(
            selected_items[0],
            "values",
        )

        self.selected_user_id = int(values[0])
        self.full_name_var.set(values[1])
        self.username_var.set(values[2])
        self.role_var.set(values[3])
        self.is_active_var.set(values[4] == "Active")
        self.password_var.set("")
        self.confirm_password_var.set("")

    def clear_form(self) -> None:
        self.selected_user_id = None

        self.full_name_var.set("")
        self.username_var.set("")
        self.password_var.set("")
        self.confirm_password_var.set("")
        self.role_var.set("Cashier")
        self.is_active_var.set(True)

        for selected_item in self.user_table.selection():
            self.user_table.selection_remove(
                selected_item
            )

        self.full_name_entry.focus()