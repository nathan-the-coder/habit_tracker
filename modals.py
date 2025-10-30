import customtkinter
from custom_widgets import InputBox, DatePicker

class ModalDialog(customtkinter.CTkToplevel):
    """Base class for creating modal dialogs with CustomTkinter."""
    def __init__(self, parent, title="Dialog", *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self.transient(parent)
        self.title(title)
        self.result = None
        self.grab_set()
        self.protocol("WM_DELETE_WINDOW", self.on_close)
        self.geometry(f"+{parent.winfo_x() + 100}+{parent.winfo_y() + 100}")

    def on_close(self):
        """Method to handle closing the dialog."""
        self.grab_release()
        self.destroy()

    def wait_for_result(self):
        """Blocks execution until the window is destroyed and returns the result."""
        self.parent.wait_window(self)
        return self.result

class AddHabitDialog(ModalDialog):
    """Custom dialog for a text entry."""
    def __init__(self, parent, title):
        super().__init__(parent, title=title)
        
        self.geometry("400x400")

        title_font = ("Arial", 20, "bold")
        self.title_label = customtkinter.CTkLabel(self, text=title, font=title_font)
        self.title_label.pack(padx=10, pady=10)

        container = customtkinter.CTkFrame(self, fg_color="transparent")
        container.pack(padx=20, pady=10, fill="both", expand=True)

        container.grid_columnconfigure(0, weight=1)
        container.grid_columnconfigure(1, weight=3)

        # -- ROW 0: Title --
        self.title_input = InputBox(container, "Title")
        self.title_input.grid(row=0, column=0, columnspan=2, padx=10, pady=10, sticky="ew")

        # -- ROW 1: Description --
        self.desc_input = InputBox(container, "Description")
        self.desc_input.grid(row=1, column=0, columnspan=2, padx=10, pady=10, sticky="ew")

        # -- ROW 2: Location --
        self.location_input = InputBox(container, "Location")
        self.location_input.grid(row=2, column=0, columnspan=2, padx=10, pady=10, sticky="ew")
        
        # -- ROW 3: Date --
        self.date_input = DatePicker(container, "Date")
        self.date_input.grid(row=3, column=0, columnspan=2, padx=10, pady=10, sticky="ew")
        
        self.ok_button = customtkinter.CTkButton(self, text="OK", command=self.on_ok)
        self.ok_button.pack(side="right", padx=20, pady=(10, 20))
        self.cancel_button = customtkinter.CTkButton(self, text="Cancel", command=self.on_cancel)
        self.cancel_button.pack(side="right", padx=(20, 0), pady=(10, 20))

    def on_ok(self):
        habit_info = {
            "title": self.title_input.get_data(),
            "description": self.desc_input.get_data(),
            "location": self.location_input.get_data(),
            "date": self.date_input.get_data()
        }
        self.result = habit_info
        print(self.result)
        self.on_close()

    def on_cancel(self):
        self.result = None
        self.on_close()
