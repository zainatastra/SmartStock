import tkinter as tk
from tkinter import messagebox, ttk

from app.services.category_service import CategoryService


class CategoryView:
    def __init__(self, root: tk.Tk) -> None:
        self.window = tk.Toplevel(root)
        self.window.title("SmartStock - Category Management")
        self.window.geometry("850x560")
        self.window.minsize(760, 500)

        self.selected_category_id: int | None = None

        self.name_var = tk.StringVar()
        self.description_var = tk.StringVar()

        self.build_interface()
        self.load_categories()

    def build_interface(self) -> None:
        title_label = ttk.Label(
            self.window,
            text="Category Management",
            font=("Arial", 20, "bold"),
        )
        title_label.pack(pady=(20, 5))

        student_label = ttk.Label(
            self.window,
            text="ZAIN UL ABIDEEN - FA21-BSSE-177",
            font=("Arial", 9),
        )
        student_label.pack(pady=(0, 15))

        form_frame = ttk.LabelFrame(
            self.window,
            text="Category Details",
            padding=15,
        )
        form_frame.pack(
            fill="x",
            padx=25,
            pady=10,
        )

        ttk.Label(
            form_frame,
            text="Name",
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
            width=35,
        )
        self.name_entry.grid(
            row=0,
            column=1,
            padx=5,
            pady=6,
            sticky="ew",
        )

        ttk.Label(
            form_frame,
            text="Description",
        ).grid(
            row=1,
            column=0,
            sticky="w",
            padx=5,
            pady=6,
        )

        self.description_entry = ttk.Entry(
            form_frame,
            textvariable=self.description_var,
            width=35,
        )
        self.description_entry.grid(
            row=1,
            column=1,
            padx=5,
            pady=6,
            sticky="ew",
        )

        button_frame = ttk.Frame(form_frame)
        button_frame.grid(
            row=2,
            column=0,
            columnspan=2,
            pady=(12, 0),
        )

        ttk.Button(
            button_frame,
            text="Add",
            command=self.add_category,
        ).grid(row=0, column=0, padx=5)

        ttk.Button(
            button_frame,
            text="Update",
            command=self.update_category,
        ).grid(row=0, column=1, padx=5)

        ttk.Button(
            button_frame,
            text="Delete",
            command=self.delete_category,
        ).grid(row=0, column=2, padx=5)

        ttk.Button(
            button_frame,
            text="Clear",
            command=self.clear_form,
        ).grid(row=0, column=3, padx=5)

        form_frame.columnconfigure(1, weight=1)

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
            "description",
        )

        self.category_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse",
        )

        self.category_table.heading("id", text="ID")
        self.category_table.heading("name", text="Category Name")
        self.category_table.heading(
            "description",
            text="Description",
        )

        self.category_table.column(
            "id",
            width=70,
            anchor="center",
        )
        self.category_table.column(
            "name",
            width=220,
        )
        self.category_table.column(
            "description",
            width=450,
        )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.category_table.yview,
        )

        self.category_table.configure(
            yscrollcommand=scrollbar.set,
        )

        self.category_table.pack(
            side="left",
            fill="both",
            expand=True,
        )

        scrollbar.pack(
            side="right",
            fill="y",
        )

        self.category_table.bind(
            "<<TreeviewSelect>>",
            self.on_category_selected,
        )

    def load_categories(self) -> None:
        for item in self.category_table.get_children():
            self.category_table.delete(item)

        try:
            categories = CategoryService.get_all()

            for category in categories:
                self.category_table.insert(
                    "",
                    "end",
                    values=(
                        category["id"],
                        category["name"],
                        category["description"] or "",
                    ),
                )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to load categories:\n{error}",
                parent=self.window,
            )

    def add_category(self) -> None:
        try:
            CategoryService.create(
                self.name_var.get(),
                self.description_var.get(),
            )

            messagebox.showinfo(
                "Success",
                "Category added successfully.",
                parent=self.window,
            )

            self.clear_form()
            self.load_categories()

        except ValueError as error:
            messagebox.showwarning(
                "Validation Error",
                str(error),
                parent=self.window,
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to add category:\n{error}",
                parent=self.window,
            )

    def update_category(self) -> None:
        if self.selected_category_id is None:
            messagebox.showwarning(
                "Selection Required",
                "Please select a category to update.",
                parent=self.window,
            )
            return

        try:
            CategoryService.update(
                self.selected_category_id,
                self.name_var.get(),
                self.description_var.get(),
            )

            messagebox.showinfo(
                "Success",
                "Category updated successfully.",
                parent=self.window,
            )

            self.clear_form()
            self.load_categories()

        except ValueError as error:
            messagebox.showwarning(
                "Validation Error",
                str(error),
                parent=self.window,
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to update category:\n{error}",
                parent=self.window,
            )

    def delete_category(self) -> None:
        if self.selected_category_id is None:
            messagebox.showwarning(
                "Selection Required",
                "Please select a category to delete.",
                parent=self.window,
            )
            return

        confirmed = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this category?",
            parent=self.window,
        )

        if not confirmed:
            return

        try:
            CategoryService.delete(
                self.selected_category_id,
            )

            messagebox.showinfo(
                "Success",
                "Category deleted successfully.",
                parent=self.window,
            )

            self.clear_form()
            self.load_categories()

        except ValueError as error:
            messagebox.showwarning(
                "Cannot Delete",
                str(error),
                parent=self.window,
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to delete category:\n{error}",
                parent=self.window,
            )

    def on_category_selected(self, event: tk.Event) -> None:
        selected_items = self.category_table.selection()

        if not selected_items:
            return

        selected_item = selected_items[0]
        values = self.category_table.item(
            selected_item,
            "values",
        )

        self.selected_category_id = int(values[0])
        self.name_var.set(values[1])
        self.description_var.set(values[2])

    def clear_form(self) -> None:
        self.selected_category_id = None
        self.name_var.set("")
        self.description_var.set("")

        for selected_item in self.category_table.selection():
            self.category_table.selection_remove(selected_item)

        self.name_entry.focus()