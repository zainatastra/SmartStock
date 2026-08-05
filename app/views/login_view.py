import tkinter as tk
from tkinter import messagebox, ttk
from typing import Callable

from app.services.auth_service import AuthService


class LoginView:
    def __init__(
        self,
        root: tk.Tk,
        on_login_success: Callable[[dict], None],
    ) -> None:
        self.root = root
        self.on_login_success = on_login_success

        self.frame = ttk.Frame(root, padding=40)
        self.frame.pack(expand=True)

        title_label = ttk.Label(
            self.frame,
            text="SmartStock",
            font=("Arial", 26, "bold"),
        )
        title_label.grid(
            row=0,
            column=0,
            columnspan=2,
            pady=(0, 8),
        )

        subtitle_label = ttk.Label(
            self.frame,
            text="Inventory and Sales Management System",
            font=("Arial", 11),
        )
        subtitle_label.grid(
            row=1,
            column=0,
            columnspan=2,
            pady=(0, 25),
        )

        student_label = ttk.Label(
            self.frame,
            text="ZAIN UL ABIDEEN - FA21-BSSE-177",
            font=("Arial", 9),
        )
        student_label.grid(
            row=2,
            column=0,
            columnspan=2,
            pady=(0, 25),
        )

        ttk.Label(
            self.frame,
            text="Username",
        ).grid(
            row=3,
            column=0,
            sticky="w",
            pady=6,
        )

        self.username_entry = ttk.Entry(
            self.frame,
            width=30,
        )
        self.username_entry.grid(
            row=3,
            column=1,
            pady=6,
        )

        ttk.Label(
            self.frame,
            text="Password",
        ).grid(
            row=4,
            column=0,
            sticky="w",
            pady=6,
        )

        self.password_entry = ttk.Entry(
            self.frame,
            width=30,
            show="*",
        )
        self.password_entry.grid(
            row=4,
            column=1,
            pady=6,
        )

        login_button = ttk.Button(
            self.frame,
            text="Login",
            command=self.handle_login,
        )
        login_button.grid(
            row=5,
            column=0,
            columnspan=2,
            pady=(20, 0),
            ipadx=30,
        )

        self.username_entry.focus()

        self.root.bind(
            "<Return>",
            lambda event: self.handle_login(),
        )

    def handle_login(self) -> None:
        username = self.username_entry.get()
        password = self.password_entry.get()

        user = AuthService.login(
            username,
            password,
        )

        if user is None:
            messagebox.showerror(
                "Login Failed",
                "Invalid username, password, or inactive account.",
            )
            return

        messagebox.showinfo(
            "Login Successful",
            f"Welcome, {user['full_name']}.",
        )

        self.frame.destroy()
        self.on_login_success(user)