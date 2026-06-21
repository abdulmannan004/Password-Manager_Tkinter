import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

# SECURITY MODULE IMPORT
from security import verify_master_password


class LoginScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(bg="#f5f6fa")

        center_frame = tk.Frame(self, bg="#f5f6fa")
        center_frame.place(relx=0.5, rely=0.5, anchor="center")

        # Title
        title_label = ttk.Label(
            center_frame,
            text="Password Manager Vault",
            font=("Segoe UI", 24, "bold"),
            background="#f5f6fa"
        )
        title_label.pack(pady=(0, 40))

        # Label
        ttk.Label(
            center_frame,
            text="Master Password:",
            font=("Segoe UI", 12),
            background="#f5f6fa"
        ).pack(anchor="w")

        # Entry
        self.password_entry = ttk.Entry(
            center_frame,
            show="*",
            font=("Segoe UI", 12),
            width=35
        )
        self.password_entry.pack(pady=(5, 30), ipady=6)

        # Button
        login_btn = ttk.Button(
            center_frame,
            text="Login",
            command=self.handle_login,
            width=20
        )
        login_btn.pack(ipady=5)

    # ---------------- LOGIN LOGIC ----------------

    def handle_login(self):
        password = self.password_entry.get().strip()

        if not password:
            messagebox.showwarning("Warning", "Please enter your Master Password.")
            return

        # REAL AUTH CHECK
        if verify_master_password(password):
            messagebox.showinfo("Success", "Login Successful")

            print("[LOGIN SUCCESS]")

            self.password_entry.delete(0, tk.END)
            self.controller.show_frame("DashboardScreen")

        else:
            messagebox.showerror("Error", "Wrong Master Password!")
            print("[LOGIN FAILED]")

            self.password_entry.delete(0, tk.END)