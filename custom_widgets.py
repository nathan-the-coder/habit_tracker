import customtkinter as ctk
from tkcalendar import DateEntry

class InputBox(ctk.CTkFrame):
    def __init__(self, parent, label_text):
        super().__init__(parent, fg_color="transparent")
        
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=3)
        
        self.label = ctk.CTkLabel(self, text=label_text)
        self.label.grid(row=0, column=0, padx=10, pady=10, sticky="w")
        
        self.entry = ctk.CTkEntry(self)
        self.entry.grid(row=0, column=1, padx=10, pady=10, sticky="ew")

    def get_data(self):
        return self.entry.get()

class DatePicker(ctk.CTkFrame):
    def __init__(self, parent, label_text):
        super().__init__(parent, fg_color="transparent")
        
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=3)
        
        self.label = ctk.CTkLabel(self, text=label_text)
        self.label.grid(row=0, column=0, padx=10, pady=10, sticky="w")
        
        date_var = ctk.StringVar(self, value="Enter a Date")
        self.entry = DateEntry(self, width=20, textvariable=date_var, justify='left', font=('Roboto', 14, 'bold'))
        self.entry.grid(row=0, column=1, padx=10, pady=10, sticky="ew")

    def get_data(self):
        return self.entry.get_date()
