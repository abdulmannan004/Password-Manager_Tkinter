import tkinter as tk
from tkinter import ttk

from screens.login import LoginScreen
from screens.dashboard import DashboardScreen
from screens.add_password import AddPasswordScreen
from app_controller import AppController


class PasswordManagerGUI(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Password Manager")
        self.geometry("800x600")
        self.minsize(800, 600)

        # Style configuration
        self.style = ttk.Style(self)
        if 'clam' in self.style.theme_names():
            self.style.theme_use('clam')

        # ✅ Controller attached properly
        self.app_controller = AppController()

        # Main container
        self.container = tk.Frame(self)
        self.container.pack(fill="both", expand=True)

        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.frames = {}

        # Initialize screens
        for F in (LoginScreen, DashboardScreen, AddPasswordScreen):
            page_name = F.__name__
            frame = F(parent=self.container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        # Start screen
        self.show_frame("LoginScreen")

    def show_frame(self, page_name):
        frame = self.frames[page_name]
        frame.tkraise()

        if hasattr(frame, "on_show"):
            frame.on_show()


# Run app
if __name__ == "__main__":
    app = PasswordManagerGUI()
    app.mainloop()