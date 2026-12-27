import tkinter as tk
from tkinter import ttk, messagebox
from .visualizers import StructureWindow, AlgorithmWindow
from features.learning_app import LearningFeaturesWindow

class DataStructureVisualizerApp(tk.Tk):
    def __init__(self, Stack, LinearQueue, CircularQueue, LinkedList, BinarySearchTree):
        super().__init__()
        self.title("Data Structure Visualizer")
        self.geometry("1000x680")
        self.minsize(820, 580)
        self.configure(bg="#f3f6fb")
        self.classes = {
            "Stack": Stack,
            "Linear Queue": LinearQueue,
            "Circular Queue": CircularQueue,
            "Linked List": LinkedList,
            "Binary Search Tree": BinarySearchTree,
        }
        self.current = None
        self._style()
        self.show_home()

    def _style(self):
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TButton", font=("Arial", 11), padding=8)
        style.configure("Title.TLabel", font=("Arial", 25, "bold"),
                        background="#f3f6fb", foreground="#172554")
        style.configure("Sub.TLabel", font=("Arial", 11),
                        background="#f3f6fb", foreground="#475569")
        style.configure("Card.TButton", font=("Arial", 13, "bold"),
                        padding=18)

    def clear(self):
        if self.current is not None:
            self.current.destroy()
        self.current = tk.Frame(self, bg="#f3f6fb")
        self.current.pack(fill="both", expand=True, padx=28, pady=24)

    def show_home(self):
        self.clear()
        tk.Label(self.current, text="DATA STRUCTURE VISUALIZER",
                 font=("Arial", 27, "bold"), bg="#f3f6fb",
                 fg="#172554").pack(pady=(75, 12))
        tk.Label(self.current, text="Learn data structures and algorithms step by step",
                 font=("Arial", 13), bg="#f3f6fb", fg="#475569").pack(pady=8)
        ttk.Button(self.current, text="Start Learning",
                   command=self.show_dashboard).pack(pady=35, ipadx=25, ipady=8)
        tk.Label(self.current, text="Python • Tkinter • Interactive Learning",
                 bg="#f3f6fb", fg="#64748b", font=("Arial", 10)).pack(side="bottom", pady=20)

    def show_dashboard(self):
        self.clear()
        ttk.Label(self.current, text="Learning Dashboard",
                  style="Title.TLabel").pack(anchor="w", pady=(8, 4))
        ttk.Label(self.current, text="Choose a data structure or algorithm to explore.",
                  style="Sub.TLabel").pack(anchor="w", pady=(0, 22))

        section1 = tk.LabelFrame(self.current, text="Data Structures",
                                bg="#f3f6fb", fg="#172554",
                                font=("Arial", 12, "bold"), padx=15, pady=15)
        section1.pack(fill="x", pady=8)
        for i, name in enumerate(self.classes):
            ttk.Button(section1, text=name, style="Card.TButton",
                       command=lambda n=name: self.open_structure(n)).grid(
                           row=i // 3, column=i % 3, padx=8, pady=8, sticky="ew")
        for col in range(3):
            section1.grid_columnconfigure(col, weight=1)

        section2 = tk.LabelFrame(self.current, text="Algorithms",
                                bg="#f3f6fb", fg="#172554",
                                font=("Arial", 12, "bold"), padx=15, pady=15)
        section2.pack(fill="x", pady=12)
        for i, name in enumerate(("Linear Search", "Binary Search", "Bubble Sort")):
            ttk.Button(section2, text=name, style="Card.TButton",
                       command=lambda n=name: self.open_algorithm(n)).grid(
                           row=0, column=i, padx=8, pady=8, sticky="ew")
            section2.grid_columnconfigure(i, weight=1)

        ttk.Button(self.current,text="Learning Centre", command=self.open_learning).pack(anchor="e",pady=10)

        ttk.Button(self.current, text="Home", command=self.show_home).pack(anchor="e", pady=10)

    def open_learning(self):
       self.clear()

       ttk.Button(
        self.current,
        text="← Dashboard",
        command=self.show_dashboard
    ).pack(anchor="w", pady=8)

       LearningFeaturesWindow(
        self.current
    ).pack(fill="both", expand=True)

    def open_structure(self, name):
        self.clear()
        StructureWindow(self.current, name, self.classes[name],
                        back_callback=self.show_dashboard).pack(fill="both", expand=True)

    def open_algorithm(self, name):
        self.clear()
        AlgorithmWindow(self.current, name,
                        back_callback=self.show_dashboard).pack(fill="both", expand=True)
