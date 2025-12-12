import _tkinter as tk
from tkinter import ttk,messagebox
from PIL import image,imagetk
class resturanthandelingmanigment:
    def __init__(self,root):
        self.root=root
        self.root.title("resturant mannigemet system")
        self.root.geometry("800x600")
        
        self.menu_items={
            "fries meal":2,
            "lunch meal":2,
            "burger meal":3,
            "pizza meal":4,
            "chese burger":2.5,
            "drinks":1
        }
        self.exchange_rate = 91
        self.setup_background()
        frame=ttk.Frame(self.root)
        frame.place(relk=0.5,rely=0.5,anchor=tk.center)
        ttk.Label(
            frame, text="Restaurant Order Management", font=("Arial", 20, "bold")
            ).grid(row=0, columnspan=3, padx=10, pady=10)

self.menu_labels = {}

self.menu_quantities = {}