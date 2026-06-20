import tkinter as tk
from tkinter import ttk
from screens.login import LoginScreen
from screens.dashboard import DashboardScreen
from screens.add_password import AddPasswordScreen

class PasswordManagerGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Password Manager")
        self.geometry("800x600")
        self.minsize(800, 600)

        # Style configuration for a modern look
        self.style = ttk.Style(self)
        if 'clam' in self.style.theme_names():
            self.style.theme_use('clam')
            
        # Shared application state (Mock Database)
        self.dummy_database = [
            {"id": 1, "website": "Google", "username": "john_doe@gmail.com", "password": "google_password_123", "category": "Email", "date_added": "2023-11-01"},
            {"id": 2, "website": "GitHub", "username": "john_dev", "password": "github_password_456", "category": "Development", "date_added": "2023-11-05"},
            {"id": 3, "website": "Bank of America", "username": "jdoe99", "password": "banking_secure_789", "category": "Banking", "date_added": "2023-11-10"}
        ]
        self.next_id = 4
        
        # Container to hold all screens
        self.container = tk.Frame(self)
        self.container.pack(fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        
        # Initialize all screens and stack them in the container
        for F in (LoginScreen, DashboardScreen, AddPasswordScreen):
            page_name = F.__name__
            frame = F(parent=self.container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        # Start with the login screen
        self.show_frame("LoginScreen")

    def show_frame(self, page_name):
        """Show a frame for the given page name"""
        frame = self.frames[page_name]
        frame.tkraise()
        # Optionally trigger a refresh when a frame is shown
        if hasattr(frame, 'on_show'):
            frame.on_show()

if __name__ == "__main__":
    app = PasswordManagerGUI()
    app.mainloop()
