import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import datetime

class AddPasswordScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(bg="#ffffff")

        # Main content container
        center_frame = tk.Frame(self, bg="#ffffff")
        center_frame.place(relx=0.5, rely=0.5, anchor="center")

        title_label = ttk.Label(
            center_frame, 
            text="Add New Password", 
            font=("Segoe UI", 22, "bold"), 
            background="#ffffff"
        )
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 30), sticky="w")

        # Form Styling
        font_style = ("Segoe UI", 11)
        bg_color = "#ffffff"

        # --- Website Field ---
        ttk.Label(center_frame, text="Website:", font=font_style, background=bg_color).grid(row=1, column=0, pady=10, sticky="w")
        self.website_entry = ttk.Entry(center_frame, font=font_style, width=40)
        self.website_entry.grid(row=1, column=1, columnspan=2, pady=10, ipady=4)

        # --- Username Field ---
        ttk.Label(center_frame, text="Username/Email:", font=font_style, background=bg_color).grid(row=2, column=0, pady=10, sticky="w")
        self.username_entry = ttk.Entry(center_frame, font=font_style, width=40)
        self.username_entry.grid(row=2, column=1, columnspan=2, pady=10, ipady=4)

        # --- Password Field with Generate Button ---
        ttk.Label(center_frame, text="Password:", font=font_style, background=bg_color).grid(row=3, column=0, pady=10, sticky="w")
        self.password_entry = ttk.Entry(center_frame, font=font_style, width=28)
        self.password_entry.grid(row=3, column=1, pady=10, ipady=4, sticky="w")
        
        gen_btn = ttk.Button(center_frame, text="Generate Strong", command=self.handle_generate)
        gen_btn.grid(row=3, column=2, padx=(5, 0), ipady=3, sticky="w")

        # --- Category Field ---
        ttk.Label(center_frame, text="Category:", font=font_style, background=bg_color).grid(row=4, column=0, pady=10, sticky="w")
        self.category_combo = ttk.Combobox(
            center_frame, 
            font=font_style, 
            width=38, 
            values=["Email", "Social Media", "Development", "Banking", "Gaming", "Other"],
            state="readonly"
        )
        self.category_combo.grid(row=4, column=1, columnspan=2, pady=10, ipady=4)
        self.category_combo.set("Other")

        # --- Bottom Action Buttons ---
        btn_frame = tk.Frame(center_frame, bg=bg_color)
        btn_frame.grid(row=5, column=0, columnspan=3, pady=40, sticky="ew")

        back_btn = ttk.Button(btn_frame, text="← Back to Dashboard", command=self.go_back)
        back_btn.pack(side="left", ipady=5)

        save_btn = ttk.Button(btn_frame, text="Save Password", command=self.handle_save)
        save_btn.pack(side="right", ipady=5)

    def clear_form(self):
        """Helper to clear fields after saving or going back."""
        self.website_entry.delete(0, tk.END)
        self.username_entry.delete(0, tk.END)
        self.password_entry.delete(0, tk.END)
        self.category_combo.set("Other")

    def handle_generate(self):
        """Placeholder for password generator."""
        print("[UI Event] Generate password clicked")
        # Dummy generated password for UI testing
        dummy_password = "K8@pL92#GenXYZ"
        self.password_entry.delete(0, tk.END)
        self.password_entry.insert(0, dummy_password)

    def handle_save(self):
        """Simulates saving a new password to the shared dummy database."""
        website = self.website_entry.get().strip()
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        category = self.category_combo.get()

        if not website or not username or not password:
            messagebox.showwarning("Validation Error", "Website, Username, and Password fields are required.")
            return

        print(f"[UI Event] Saving new record: {website} | {username} | {category}")
        
        # Simulate creating a new record
        new_id = self.controller.next_id
        self.controller.next_id += 1
        date_str = datetime.date.today().strftime("%Y-%m-%d")

        new_record = {
            "id": new_id,
            "website": website,
            "username": username,
            "password": password,
            "category": category,
            "date_added": date_str
        }

        # Append to the shared state dummy database
        self.controller.dummy_database.append(new_record)

        messagebox.showinfo(
            "Success", 
            f"Password for '{website}' saved successfully to the shared state!"
        )
        
        self.clear_form()
        self.controller.show_frame("DashboardScreen")

    def go_back(self):
        """Navigate back to the dashboard."""
        self.clear_form()
        self.controller.show_frame("DashboardScreen")
