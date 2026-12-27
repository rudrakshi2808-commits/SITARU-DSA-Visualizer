import tkinter as tk
from tkinter import ttk, messagebox


BG = "#f3f6fb"
INK = "#172554"
BLUE = "#2563eb"


class StructureWindow(tk.Frame):
    def __init__(self, parent, name, structure_class, back_callback):
        super().__init__(parent, bg=BG)
        self.name = name
        self.obj = structure_class(8) if name == "Circular Queue" else structure_class()
        self.back_callback = back_callback
        self._build()

    def _build(self):
        top = tk.Frame(self, bg=BG)
        top.pack(fill="x", pady=(0, 12))
        ttk.Button(top, text="← Dashboard", command=self.back_callback).pack(side="left")
        tk.Label(top, text=f"{self.name} Visualizer", bg=BG, fg=INK,
                 font=("Arial", 21, "bold")).pack(side="left", padx=18)

        controls = tk.LabelFrame(self, text="Operations", bg=BG, fg=INK,
                                 padx=12, pady=12, font=("Arial", 11, "bold"))
        controls.pack(fill="x", pady=8)
        self.value = tk.StringVar()
        ttk.Entry(controls, textvariable=self.value, width=15).grid(row=0, column=0, padx=5, pady=5)
        self.position = tk.StringVar()
        ttk.Entry(controls, textvariable=self.position, width=10).grid(row=0, column=1, padx=5, pady=5)
        ttk.Label(controls, text="Position (Linked List only)").grid(row=1, column=1)
        self._button(controls, "Insert / Enqueue / Push", self.insert).grid(row=0, column=2, padx=4)
        self._button(controls, "Delete / Dequeue / Pop", self.delete).grid(row=0, column=3, padx=4)
        self._button(controls, "Search / Peek", self.search_or_peek).grid(row=0, column=4, padx=4)
        self._button(controls, "Clear", self.clear_data).grid(row=0, column=5, padx=4)

        self.canvas = tk.Canvas(self, bg="white", height=310, highlightthickness=1,
                                highlightbackground="#cbd5e1")
        self.canvas.pack(fill="both", expand=True, pady=10)
        self.status = tk.StringVar(value="Enter a value and choose an operation.")
        tk.Label(self, textvariable=self.status, bg=BG, fg="#334155",
                 font=("Arial", 11)).pack(anchor="w", pady=6)
        self.redraw()

    def _button(self, parent, text, command):
        return ttk.Button(parent, text=text, command=command)

    def _get_value(self):
        raw = self.value.get().strip()
        if not raw:
            raise ValueError("Please enter a value first.")
        try:
            return int(raw)
        except ValueError:
            return raw

    def insert(self):
        try:
            value = self._get_value()
            if self.name == "Stack":
                ok = self.obj.push(value)
            elif self.name in ("Linear Queue", "Circular Queue"):
                ok = self.obj.enqueue(value)
            elif self.name == "Linked List":
                pos = self.position.get().strip()
                if pos:
                    ok = self.obj.insert_at_position(value, int(pos))
                else:
                    ok = self.obj.insert_at_end(value)
            else:
                ok = self.obj.insert(value)
            self.status.set("Inserted successfully." if ok is not False else "Insert failed (full queue/duplicate/invalid position).")
            self.redraw()
        except (ValueError, TypeError) as exc:
            messagebox.showerror("Invalid input", str(exc))

    def delete(self):
        try:
            if self.name == "Stack":
                result = self.obj.pop()
            elif self.name in ("Linear Queue", "Circular Queue"):
                result = self.obj.dequeue()
            elif self.name == "Linked List":
                raw = self.value.get().strip()
                if raw:
                    try:
                        result = self.obj.delete_by_value(int(raw))
                    except ValueError:
                        result = self.obj.delete_by_value(raw)
                else:
                    messagebox.showinfo("Delete", "Enter the value to delete in the input box.")
                    return
            else:
                result = self.obj.delete(self._get_value())
            self.status.set(f"Deleted/removed: {result}" if result is not None and result is not False else "Nothing was deleted.")
            self.redraw()
        except (ValueError, TypeError) as exc:
            messagebox.showerror("Invalid input", str(exc))

    def search_or_peek(self):
        try:
            if self.name == "Stack":
                result = self.obj.peek()
            elif self.name in ("Linear Queue", "Circular Queue"):
                result = f"Front: {self.obj.front()}, Rear: {self.obj.rear()}"
            elif self.name == "Linked List":
                result = self.obj.search(self._get_value())
            else:
                result = self.obj.search(self._get_value())
            self.status.set(f"Result: {result}")
        except (ValueError, TypeError) as exc:
            messagebox.showerror("Invalid input", str(exc))

    def clear_data(self):
        self.obj.clear()
        self.status.set("Structure cleared.")
        self.redraw()

    def redraw(self):
        self.canvas.delete("all")
        if self.name == "Binary Search Tree":
            self._draw_tree()
            return
        values = self.obj.display()
        if not values:
            self.canvas.create_text(350, 130, text="Structure is empty",
                                    fill="#64748b", font=("Arial", 16))
            return
        width = max(self.canvas.winfo_width(), 700)
        if self.name in ("Stack",):
            x = width // 2
            y = 245
            for i, value in enumerate(values):
                yy = y - i * 48
                self.canvas.create_rectangle(x-65, yy-35, x+65, yy+5,
                                             fill="#dbeafe", outline=BLUE, width=2)
                self.canvas.create_text(x, yy-15, text=str(value), fill=INK,
                                        font=("Arial", 12, "bold"))
            self.canvas.create_text(x+105, y-(len(values)-1)*48-15,
                                    text="TOP", fill="#dc2626", font=("Arial", 10, "bold"))
        else:
            box_w = min(95, max(55, (width - 60) // max(len(values), 1) - 8))
            total = len(values) * (box_w + 8)
            start = max(20, (width-total)//2)
            for i, value in enumerate(values):
                x = start + i*(box_w+8)
                self.canvas.create_rectangle(x, 125, x+box_w, 175,
                                             fill="#dbeafe", outline=BLUE, width=2)
                self.canvas.create_text(x+box_w/2, 150, text=str(value),
                                        fill=INK, font=("Arial", 12, "bold"))
                if self.name in ("Linear Queue", "Circular Queue"):
                    self.canvas.create_text(x+box_w/2, 195,
                                            text="FRONT" if i == 0 else ("REAR" if i == len(values)-1 else ""),
                                            fill="#dc2626", font=("Arial", 9, "bold"))
                if self.name == "Linked List" and i < len(values)-1:
                    self.canvas.create_line(x+box_w, 150, x+box_w+8, 150,
                                            arrow=tk.LAST, fill="#475569", width=2)
            if self.name == "Circular Queue" and len(values) > 1:
                self.canvas.create_text(width//2, 245,
                                        text="Circular queue: the rear can wrap around to the beginning.",
                                        fill="#475569", font=("Arial", 10))

    def _draw_tree(self):
        root = getattr(self.obj, "root", None)
        if root is None:
            self.canvas.create_text(350, 130, text="Tree is empty",
                                    fill="#64748b", font=("Arial", 16))
            return
        width = max(self.canvas.winfo_width(), 700)
        def draw(node, x, y, gap):
            if node.left:
                self.canvas.create_line(x, y, x-gap, y+75, fill="#64748b", width=2)
                draw(node.left, x-gap, y+75, gap/2)
            if node.right:
                self.canvas.create_line(x, y, x+gap, y+75, fill="#64748b", width=2)
                draw(node.right, x+gap, y+75, gap/2)
            self.canvas.create_oval(x-22, y-22, x+22, y+22,
                                    fill="#dbeafe", outline=BLUE, width=2)
            self.canvas.create_text(x, y, text=str(node.data),
                                    fill=INK, font=("Arial", 10, "bold"))
        draw(root, width//2, 45, width//4)


class AlgorithmWindow(tk.Frame):
    def __init__(self, parent, name, back_callback):
        super().__init__(parent, bg=BG)
        self.name = name
        self.back_callback = back_callback
        self.values = []
        self.steps = []
        self.step_index = 0
        self._build()

    def _build(self):
        top = tk.Frame(self, bg=BG)
        top.pack(fill="x", pady=(0, 12))
        ttk.Button(top, text="← Dashboard", command=self.back_callback).pack(side="left")
        tk.Label(top, text=f"{self.name} Visualizer", bg=BG, fg=INK,
                 font=("Arial", 21, "bold")).pack(side="left", padx=18)

        controls = tk.Frame(self, bg=BG)
        controls.pack(fill="x", pady=12)
        self.input_var = tk.StringVar(value="8, 3, 6, 1, 5")
        ttk.Entry(controls, textvariable=self.input_var, width=35).pack(side="left", padx=5)
        self.target_var = tk.StringVar(value="6")
        ttk.Entry(controls, textvariable=self.target_var, width=10).pack(side="left", padx=5)
        ttk.Label(controls, text="Target (search only)").pack(side="left")
        ttk.Button(controls, text="Prepare", command=self.prepare).pack(side="left", padx=5)
        ttk.Button(controls, text="Next Step", command=self.next_step).pack(side="left", padx=5)
        ttk.Button(controls, text="Reset", command=self.reset).pack(side="left", padx=5)

        self.canvas = tk.Canvas(self, bg="white", height=300,
                                highlightthickness=1, highlightbackground="#cbd5e1")
        self.canvas.pack(fill="both", expand=True, pady=10)
        self.status = tk.StringVar(value="Enter comma-separated numbers, then select Prepare.")
        tk.Label(self, textvariable=self.status, bg=BG, fg="#334155",
                 font=("Arial", 11)).pack(anchor="w", pady=6)
        self.speed = tk.StringVar(value="Normal")
        speedrow = tk.Frame(self, bg=BG)
        speedrow.pack(anchor="e")
        ttk.Label(speedrow, text="Animation speed:").pack(side="left")
        ttk.Combobox(speedrow, textvariable=self.speed, values=("Slow", "Normal", "Fast"),
                     state="readonly", width=9).pack(side="left", padx=5)

    def _parse(self):
        try:
            values = [int(item.strip()) for item in self.input_var.get().split(",") if item.strip()]
            if not values:
                raise ValueError
            return values
        except ValueError:
            raise ValueError("Enter whole numbers separated by commas, e.g. 8, 3, 6, 1.")

    def prepare(self):
        try:
            self.values = self._parse()
            self.steps = []
            self.step_index = 0
            if self.name == "Bubble Sort":
                self._make_sort_steps()
            else:
                self._make_search_steps()
            self.status.set(f"Prepared {len(self.steps)} steps. Press Next Step.")
            self._draw()
        except ValueError as exc:
            messagebox.showerror("Invalid input", str(exc))

    def _make_sort_steps(self):
        arr = self.values.copy()
        n = len(arr)
        self.steps.append((arr.copy(), None, "Starting array"))
        for i in range(n):
            swapped = False
            for j in range(n-i-1):
                self.steps.append((arr.copy(), (j, j+1), f"Compare {arr[j]} and {arr[j+1]}"))
                if arr[j] > arr[j+1]:
                    arr[j], arr[j+1] = arr[j+1], arr[j]
                    swapped = True
                    self.steps.append((arr.copy(), (j, j+1), "Swap the two values"))
            if not swapped:
                break
        self.steps.append((arr.copy(), None, "Sorting complete"))

    def _make_search_steps(self):
        arr = self.values.copy()
        try:
            target = int(self.target_var.get())
        except ValueError:
            raise ValueError("Target must be a whole number.")
        if self.name == "Binary Search":
            arr.sort()
            self.values = arr
            low, high = 0, len(arr)-1
            while low <= high:
                mid = (low+high)//2
                self.steps.append((arr.copy(), (mid,), f"Check middle value {arr[mid]}"))
                if arr[mid] == target:
                    self.steps.append((arr.copy(), (mid,), f"Found {target} at index {mid}"))
                    break
                if arr[mid] < target:
                    low = mid+1
                else:
                    high = mid-1
            else:
                self.steps.append((arr.copy(), None, f"{target} was not found"))
        else:
            found = False
            for i, value in enumerate(arr):
                self.steps.append((arr.copy(), (i,), f"Check index {i}: {value}"))
                if value == target:
                    self.steps.append((arr.copy(), (i,), f"Found {target} at index {i}"))
                    found = True
                    break
            if not found:
                self.steps.append((arr.copy(), None, f"{target} was not found"))

    def next_step(self):
        if not self.steps:
            self.prepare()
            return
        if self.step_index >= len(self.steps):
            self.status.set("All steps completed. Press Reset to start again.")
            return
        state, highlighted, message = self.steps[self.step_index]
        self._draw(state, highlighted)
        self.status.set(f"Step {self.step_index + 1}/{len(self.steps)}: {message}")
        self.step_index += 1

    def reset(self):
        self.step_index = 0
        self._draw()
        self.status.set("Reset. Press Next Step to begin.")

    def _draw(self, state=None, highlighted=None):
        self.canvas.delete("all")
        if state is None:
            state = self.values
        if not state:
            return
        width = max(self.canvas.winfo_width(), 700)
        box_w = min(75, max(38, (width-40)//len(state)-8))
        gap = 8
        total = len(state)*(box_w+gap)-gap
        x0 = max(15, (width-total)//2)
        for i, value in enumerate(state):
            x = x0+i*(box_w+gap)
            active = highlighted is not None and i in highlighted
            fill = "#fde68a" if active else "#dbeafe"
            self.canvas.create_rectangle(x, 110, x+box_w, 165,
                                         fill=fill, outline=BLUE, width=2)
            self.canvas.create_text(x+box_w/2, 137, text=str(value),
                                    fill=INK, font=("Arial", 12, "bold"))
            self.canvas.create_text(x+box_w/2, 188, text=str(i),
                                    fill="#64748b", font=("Arial", 9))
