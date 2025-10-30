import customtkinter as ctk
import tkinter as tk
from datetime import datetime

class HabitTrackerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Configure window
        self.title("Gamified Habit Tracker")
        self.geometry("800x600")
        
        # Set appearance
        ctk.set_appearance_mode("System")
        ctk.set_default_color_theme("dark-blue")
        
        # Create main UI components
        self.create_widgets()
    
    def create_widgets(self):
        # Habit list frame
        self.habits_frame = ctk.CTkFrame(self)
        self.habits_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        # Header
        self.header = ctk.CTkLabel(
            self.habits_frame, 
            text="Your Daily Habits",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        self.header.pack(pady=10)
        
        # Add habit button
        self.add_button = ctk.CTkButton(
            self.habits_frame,
            text="+ Add New Habit",
            command=self.add_habit
        )
        self.add_button.pack(pady=10)
        
        # Placeholder for habits list
        self.habits_list = tk.Listbox(self.habits_frame)
        self.habits_list.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Progress frame
        self.progress_frame = ctk.CTkFrame(self)
        self.progress_frame.pack(pady=20, padx=20, fill="x")
        
        self.streak_label = ctk.CTkLabel(
            self.progress_frame,
            text="Current Streak: 0 days"
        )
        self.streak_label.pack(pady=10)
    
    def add_habit(self):
        # Placeholder for adding new habit
        print("Add habit functionality will be implemented here")

if __name__ == "__main__":
    app = HabitTrackerApp()
    app.mainloop()
