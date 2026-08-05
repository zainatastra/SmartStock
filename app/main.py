import tkinter as tk
from tkinter import ttk


def main() -> None:
    root = tk.Tk()
    root.title("SmartStock – Inventory and Sales Management System")
    root.geometry("1100x700")
    root.minsize(900, 600)

    title_label = ttk.Label(
        root,
        text="SmartStock",
        font=("Arial", 26, "bold"),
    )
    title_label.pack(pady=(60, 10))

    student_label = ttk.Label(
        root,
        text="ZAIN UL ABIDEEN - FA21-BSSE-177",
        font=("Arial", 11),
    )
    student_label.pack()

    status_label = ttk.Label(
        root,
        text="Application setup completed successfully.",
        font=("Arial", 12),
    )
    status_label.pack(pady=30)

    root.mainloop()


if __name__ == "__main__":
    main()