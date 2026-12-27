import tkinter as tk
from features.learning_app import LearningFeaturesWindow

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Member 3 - Learning Features Demo")
    root.geometry("1050x720")
    LearningFeaturesWindow(root).pack(fill="both", expand=True, padx=18, pady=18)
    root.mainloop()
