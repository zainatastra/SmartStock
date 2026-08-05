import tkinter as tk
from tkinter import messagebox

from app.config.database import Database
from app.views.dashboard_view import DashboardView
from app.views.login_view import LoginView


def open_dashboard(root: tk.Tk, user: dict) -> None:
    DashboardView(root, user)


def main() -> None:
    connection_ok = Database.test_connection()

    root = tk.Tk()
    root.title("SmartStock – Inventory and Sales Management System")
    root.geometry("1100x700")
    root.minsize(900, 600)

    if not connection_ok:
        messagebox.showerror(
            "Database Connection Error",
            "SmartStock could not connect to the MySQL database.",
        )
        root.destroy()
        return

    LoginView(
        root,
        lambda user: open_dashboard(root, user),
    )

    root.mainloop()


if __name__ == "__main__":
    main()