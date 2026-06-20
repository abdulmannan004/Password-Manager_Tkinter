import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

class LoginScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(bg="#f5f6fa") # Clean light background

        # Center frame to hold the login widgets
        center_frame = tk.Frame(self, bg="#f5f6fa")
        center_frame.place(relx=0.5, rely=0.5, anchor="center")

        # Title
        title_label = ttk.Label(
            center_frame, 
            text="Password Manager Vault", 
            font=("Segoe UI", 24, "bold"), 
            background="#f5f6fa",
            foreground="#2f3640"
        )
        title_label.pack(pady=(0, 40))

        # Master Password Label
        password_label = ttk.Label(
            center_frame, 
            text="Master Password:", 
            font=("Segoe UI", 12), 
            background="#f5f6fa"
        )
        password_label.pack(anchor="w")

        # Master Password Entry (Masked)
        self.password_entry = ttk.Entry(
            center_frame, 
            show="*", 
            font=("Segoe UI", 12), 
            width=35
        )
        self.password_entry.pack(pady=(5, 30), ipady=6)

        # Login Button
        login_btn = ttk.Button(
            center_frame, 
            text="Login", 
            command=self.handle_login, 
            width=20
        )
        login_btn.pack(ipady=5)

    def handle_login(self):
        """
        Placeholder login function for Member 3 to integrate with security module.
        Currently accepts any non-empty input and transitions to Dashboard.
        """
        password = self.password_entry.get()
        if not password:
            messagebox.showwarning("Warning", "Please enter your Master Password.")
            return
            
        print(f"[UI Event] Login attempted with password length: {len(password)}")
        
        # CLEAR THE FIELD for security
        self.password_entry.delete(0, tk.END) 
        
        # Redirect to dashboard
        self.controller.show_frame("DashboardScreen")
