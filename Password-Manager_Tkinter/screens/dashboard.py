import tkinter as tk
from tkinter import ttk
from tkinter import messagebox


class DashboardScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(bg="#ffffff")

        # ---------------- TOP BAR ----------------
        top_frame = tk.Frame(self, bg="#ffffff")
        top_frame.pack(fill="x", padx=20, pady=15)

        ttk.Label(
            top_frame,
            text="My Vault",
            font=("Segoe UI", 18, "bold")
        ).pack(side="left")

        # ---------------- SEARCH ----------------
        search_frame = tk.Frame(top_frame, bg="#ffffff")
        search_frame.pack(side="right")

        self.search_entry = ttk.Entry(search_frame, width=30)
        self.search_entry.pack(side="left", padx=5)

        ttk.Button(search_frame, text="Search",
                   command=self.handle_search).pack(side="left", padx=2)

        ttk.Button(search_frame, text="Reset",
                   command=self.load_database_data).pack(side="left")

        # ---------------- TABLE ----------------
        columns = ("id", "website", "username", "password", "category", "date")

        self.tree = ttk.Treeview(self, columns=columns, show="headings")

        for col in columns:
            self.tree.heading(col, text=col.title())
            self.tree.column(col, width=120)

        self.tree.pack(fill="both", expand=True, padx=20, pady=10)

        # ---------------- BUTTONS ----------------
        btn_frame = tk.Frame(self, bg="#ffffff")
        btn_frame.pack(fill="x", padx=20, pady=10)

        ttk.Button(btn_frame, text="Add Password",
                   command=self.go_to_add).pack(side="left", padx=5)

        ttk.Button(btn_frame, text="View",
                   command=self.handle_view).pack(side="left", padx=5)

        ttk.Button(btn_frame, text="Delete",
                   command=self.handle_delete).pack(side="right", padx=5)

    # ---------------- LOAD DATA ----------------
    def on_show(self):
        self.load_database_data()

    def load_database_data(self):
        self.tree.delete(*self.tree.get_children())

        records = self.controller.app_controller.get_passwords()

        for record in records:
            self.tree.insert(
                "",
                "end",
                values=(
                    record[0],
                    record[1],
                    record[2],
                    "********",
                    record[4],
                    record[5]
                )
            )

    # ---------------- SEARCH FUNCTION ----------------
    def handle_search(self):
        query = self.search_entry.get().strip()

        if not query:
            messagebox.showwarning("Warning", "Enter search text first")
            return

        results = self.controller.app_controller.search_password(query)

        self.tree.delete(*self.tree.get_children())

        for record in results:
            self.tree.insert(
                "",
                "end",
                values=(
                    record[0],
                    record[1],
                    record[2],
                    "********",
                    record[4],
                    record[5]
                )
            )

    # ---------------- VIEW ----------------
    def handle_view(self):
        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning("Warning", "Select a record first")
            return

        values = self.tree.item(selected[0], "values")

        messagebox.showinfo(
            "Record Details",
            f"Website: {values[1]}\nUsername: {values[2]}\nCategory: {values[4]}"
        )

    # ---------------- DELETE ----------------
    def handle_delete(self):
        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning("Warning", "Select record first")
            return

        values = self.tree.item(selected[0], "values")
        record_id = values[0]

        self.controller.app_controller.delete_password(record_id)

        self.tree.delete(selected[0])
        messagebox.showinfo("Deleted", "Record deleted")

    # ---------------- NAVIGATION ----------------
    def go_to_add(self):
        self.controller.show_frame("AddPasswordScreen")