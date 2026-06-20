import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from tkinter import simpledialog

class DashboardScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(bg="#ffffff")

        # --- Top Header & Search Bar ---
        top_frame = tk.Frame(self, bg="#ffffff")
        top_frame.pack(fill="x", padx=30, pady=20)

        title_label = ttk.Label(
            top_frame, 
            text="My Vault", 
            font=("Segoe UI", 20, "bold"), 
            background="#ffffff"
        )
        title_label.pack(side="left")

        search_frame = tk.Frame(top_frame, bg="#ffffff")
        search_frame.pack(side="right")

        self.search_entry = ttk.Entry(search_frame, font=("Segoe UI", 11), width=30)
        self.search_entry.pack(side="left", padx=(0, 10), ipady=4)

        search_btn = ttk.Button(search_frame, text="Search", command=self.handle_search)
        search_btn.pack(side="left", ipady=3)

        # --- Middle Area: Treeview (Data Grid) ---
        tree_frame = tk.Frame(self, bg="#ffffff")
        tree_frame.pack(fill="both", expand=True, padx=30, pady=(0, 20))

        # Vertical Scrollbar for Treeview
        tree_scroll = ttk.Scrollbar(tree_frame)
        tree_scroll.pack(side="right", fill="y")

        columns = ("id", "website", "username", "password", "category", "date_added")
        self.tree = ttk.Treeview(
            tree_frame, 
            columns=columns, 
            show="headings", 
            yscrollcommand=tree_scroll.set,
            height=15
        )
        
        # Configure headings
        self.tree.heading("id", text="ID")
        self.tree.heading("website", text="Website")
        self.tree.heading("username", text="Username")
        self.tree.heading("password", text="Password")
        self.tree.heading("category", text="Category")
        self.tree.heading("date_added", text="Date Added")

        # Configure columns alignment and width
        self.tree.column("id", width=50, anchor="center")
        self.tree.column("website", width=150, anchor="w")
        self.tree.column("username", width=150, anchor="w")
        self.tree.column("password", width=120, anchor="w")
        self.tree.column("category", width=120, anchor="center")
        self.tree.column("date_added", width=120, anchor="center")

        self.tree.pack(fill="both", expand=True)
        tree_scroll.config(command=self.tree.yview)

        # --- Bottom Area: Action Buttons ---
        bottom_frame = tk.Frame(self, bg="#ffffff")
        bottom_frame.pack(fill="x", padx=30, pady=(0, 30))

        add_btn = ttk.Button(bottom_frame, text="Add New Password", command=self.go_to_add)
        add_btn.pack(side="left", ipady=5, padx=(0, 10))

        reveal_btn = ttk.Button(bottom_frame, text="Reveal Selected Password", command=self.handle_reveal)
        reveal_btn.pack(side="left", ipady=5, padx=(0, 10))

        view_btn = ttk.Button(bottom_frame, text="View Selected Record", command=self.handle_view)
        view_btn.pack(side="left", ipady=5, padx=(0, 10))

        delete_btn = ttk.Button(bottom_frame, text="Delete Selected Record", command=self.handle_delete)
        delete_btn.pack(side="right", ipady=5)

    def on_show(self):
        """Called automatically by main.py when this frame is raised."""
        self.load_dummy_data()

    def load_dummy_data(self):
        """
        Populate the treeview with data from the shared dummy database.
        Masks the password column for visual security.
        """
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        for record in self.controller.dummy_database:
            # Mask the password
            masked_row = (
                record["id"], 
                record["website"], 
                record["username"], 
                "********", 
                record["category"], 
                record["date_added"]
            )
            self.tree.insert("", "end", values=masked_row)

    def handle_search(self):
        """Search functionality placeholder."""
        query = self.search_entry.get()
        print(f"[UI Event] Searching for: {query}")
        messagebox.showinfo("Search Placeholder", f"Member 3 will implement search logic for '{query}' here.")

    def handle_reveal(self):
        """Simulates the decryption workflow."""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a record from the list first.")
            return
            
        # Prompt for master password
        master_pw = simpledialog.askstring("Master Password", "Enter Master Password to reveal:", show='*')
        if master_pw is None: # User cancelled
            return
            
        if master_pw == "admin123":
            # Correct password - Reveal it in the treeview
            item_values = list(self.tree.item(selected[0], "values"))
            record_id = int(item_values[0])
            
            # Find the real password from our shared dummy database
            real_pw = ""
            for record in self.controller.dummy_database:
                if record["id"] == record_id:
                    real_pw = record["password"]
                    break
            
            if real_pw:
                # Update Treeview row with real password
                item_values[3] = real_pw
                self.tree.item(selected[0], values=item_values)
                print(f"[UI Event] Revealed password for ID: {record_id}")
        else:
            messagebox.showerror("Error", "Incorrect Master Password! (Hint: use admin123)")

    def handle_view(self):
        """View record functionality placeholder."""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a record from the list first.")
            return
            
        item_values = self.tree.item(selected[0], "values")
        record_id = item_values[0]
        website = item_values[1]
        
        print(f"[UI Event] View record requested for ID: {record_id} ({website})")
        messagebox.showinfo(
            "View Record", 
            f"ID: {record_id}\nWebsite: {website}\nUsername: {item_values[2]}\nCategory: {item_values[4]}\nDate Added: {item_values[5]}"
        )

    def handle_delete(self):
        """Delete record functionality placeholder."""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a record from the list first.")
            return
            
        item_values = self.tree.item(selected[0], "values")
        record_id = int(item_values[0])
        website = item_values[1]
        
        confirm = messagebox.askyesno("Confirm Deletion", f"Are you sure you want to permanently delete the password for {website}?")
        if confirm:
            print(f"[UI Event] Deleting record ID: {record_id}")
            
            # Remove from Treeview
            self.tree.delete(selected[0])
            
            # Remove from shared dummy database
            self.controller.dummy_database = [rec for rec in self.controller.dummy_database if rec["id"] != record_id]
            
            messagebox.showinfo("Deleted", f"Record for {website} deleted from dummy database.")

    def go_to_add(self):
        """Navigate to Add Password Screen."""
        self.controller.show_frame("AddPasswordScreen")
