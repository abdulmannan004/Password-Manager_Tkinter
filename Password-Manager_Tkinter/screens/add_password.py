import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import datetime
from password_generator import generate_password


class AddPasswordScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(bg="#ffffff")

        # Main container
        center_frame = tk.Frame(self, bg="#ffffff")
        center_frame.place(relx=0.5, rely=0.5, anchor="center")

        title_label = ttk.Label(
            center_frame,
            text="Add New Password",
            font=("Segoe UI", 22, "bold"),
            background="#ffffff"
        )
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 30), sticky="w")

        font_style = ("Segoe UI", 11)
        bg_color = "#ffffff"

        # Website
        ttk.Label(center_frame, text="Website:", font=font_style, background=bg_color)\
            .grid(row=1, column=0, pady=10, sticky="w")

        self.website_entry = ttk.Entry(center_frame, font=font_style, width=40)
        self.website_entry.grid(row=1, column=1, columnspan=2, pady=10, ipady=4)

        # Username
        ttk.Label(center_frame, text="Username/Email:", font=font_style, background=bg_color)\
            .grid(row=2, column=0, pady=10, sticky="w")

        self.username_entry = ttk.Entry(center_frame, font=font_style, width=40)
        self.username_entry.grid(row=2, column=1, columnspan=2, pady=10, ipady=4)

        # Password
        ttk.Label(center_frame, text="Password:", font=font_style, background=bg_color)\
            .grid(row=3, column=0, pady=10, sticky="w")

        self.password_entry = ttk.Entry(center_frame, font=font_style, width=28)
        self.password_entry.grid(row=3, column=1, pady=10, ipady=4, sticky="w")

        gen_btn = ttk.Button(
            center_frame,
            text="Generate Strong",
            command=self.handle_generate
        )
        gen_btn.grid(row=3, column=2, padx=(5, 0), ipady=3, sticky="w")

        # Category
        ttk.Label(center_frame, text="Category:", font=font_style, background=bg_color)\
            .grid(row=4, column=0, pady=10, sticky="w")

        self.category_combo = ttk.Combobox(
            center_frame,
            font=font_style,
            width=38,
            values=["Email", "Social Media", "Development", "Banking", "Gaming", "Other"],
            state="readonly"
        )
        self.category_combo.grid(row=4, column=1, columnspan=2, pady=10, ipady=4)
        self.category_combo.set("Other")

        # Buttons
        btn_frame = tk.Frame(center_frame, bg=bg_color)
        btn_frame.grid(row=5, column=0, columnspan=3, pady=40, sticky="ew")

        back_btn = ttk.Button(btn_frame, text="← Back to Dashboard", command=self.go_back)
        back_btn.pack(side="left", ipady=5)

        save_btn = ttk.Button(btn_frame, text="Save Password", command=self.handle_save)
        save_btn.pack(side="right", ipady=5)

    # ---------------- HELPERS ----------------

    def clear_form(self):
        self.website_entry.delete(0, tk.END)
        self.username_entry.delete(0, tk.END)
        self.password_entry.delete(0, tk.END)
        self.category_combo.set("Other")

    def handle_generate(self):
        """Generate strong password and fill field."""
        password = generate_password(12)
        self.password_entry.delete(0, tk.END)
        self.password_entry.insert(0, password)

    # ---------------- SAVE LOGIC ----------------

    def handle_save(self):
        website = self.website_entry.get().strip()
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        category = self.category_combo.get()

        if not website or not username or not password:
            messagebox.showwarning(
                "Validation Error",
                "Website, Username, and Password fields are required."
            )
            return

        print(f"[UI Event] Saving: {website} | {username} | {category}")

        date_str = datetime.date.today().strftime("%Y-%m-%d")

        self.controller.app_controller.add_password(
          website,
         username,
         password,
         category,
         date_str
)

        messagebox.showinfo(
            "Success",
            f"Password for '{website}' saved successfully!"
        )

        self.clear_form()
        self.controller.show_frame("DashboardScreen")

    # ---------------- NAVIGATION ----------------

    def go_back(self):
        self.clear_form()
        self.controller.show_frame("DashboardScreen")