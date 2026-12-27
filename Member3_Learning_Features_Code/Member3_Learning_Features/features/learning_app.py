import tkinter as tk
from tkinter import ttk, messagebox
from .learning_content import get_all_topics, format_topic
from .video_learning import open_video
from .quiz import get_questions, check_answer, save_quiz_result
from .real_world import get_applications
from .challenges import get_challenges
from .notes import get_notes, add_note, delete_note
from .progress import mark_topic_complete, get_progress
from .comparison import get_comparison

BG = "#f3f6fb"


class LearningFeaturesWindow(tk.Frame):
    """Embeddable learning features panel for Member 2's Tkinter application."""

    def __init__(self, parent):
        super().__init__(parent, bg=BG)
        self.topic = tk.StringVar(value="Stack")
        self._build()

    def _build(self):
        tk.Label(self, text="Learning Centre", font=("Arial", 22, "bold"),
                 bg=BG, fg="#172554").pack(anchor="w", pady=(5, 12))
        bar = tk.Frame(self, bg=BG)
        bar.pack(fill="x")
        ttk.Label(bar, text="Select topic:").pack(side="left")
        topic_box = ttk.Combobox(bar, textvariable=self.topic,
                                 values=get_all_topics(), state="readonly", width=25)
        topic_box.pack(side="left", padx=8)
        topic_box.bind("<<ComboboxSelected>>", lambda _e: self.show_learning())

        actions = tk.Frame(self, bg=BG)
        actions.pack(fill="x", pady=10)
        for label, command in [
            ("Learn", self.show_learning), ("Watch Video", self.watch_video),
            ("Quiz", self.start_quiz), ("Applications", self.show_applications),
            ("Challenges", self.show_challenges), ("Notes", self.show_notes),
            ("Progress", self.show_progress), ("Compare", self.show_comparison)
        ]:
            ttk.Button(actions, text=label, command=command).pack(side="left", padx=3, pady=3)

        self.output = tk.Text(self, wrap="word", font=("Arial", 11), height=22,
                              padx=12, pady=12)
        self.output.pack(fill="both", expand=True)
        self.show_learning()

    def _show(self, text):
        self.output.config(state="normal")
        self.output.delete("1.0", "end")
        self.output.insert("1.0", text)
        self.output.config(state="disabled")

    def show_learning(self):
        topic = self.topic.get()
        self._show(format_topic(topic))
        mark_topic_complete(topic)

    def watch_video(self):
        open_video(self.topic.get())
        self._show("Opened YouTube search results for " + self.topic.get())

    def show_applications(self):
        apps = get_applications(self.topic.get())
        self._show(self.topic.get() + " - Real-world applications\n\n" +
                   "\n".join("- " + item for item in apps))

    def show_challenges(self):
        items = get_challenges(self.topic.get())
        text = "\n\n".join(
            f"{i}. {item['title']} ({item['difficulty']})\n{item['task']}\nHint: {item['hint']}"
            for i, item in enumerate(items, 1)
        )
        self._show(text or "No challenges for this topic yet.")

    def start_quiz(self):
        questions = get_questions(self.topic.get())
        if not questions:
            messagebox.showinfo("Quiz", "No questions available for this topic.")
            return
        QuizWindow(self, self.topic.get(), questions)

    def show_notes(self):
        win = tk.Toplevel(self)
        win.title("My Notes")
        win.geometry("650x500")
        tk.Label(win, text="Title").pack(anchor="w", padx=10, pady=(10, 0))
        title = tk.Entry(win)
        title.pack(fill="x", padx=10)
        tk.Label(win, text="Note").pack(anchor="w", padx=10, pady=(10, 0))
        body = tk.Text(win, height=7)
        body.pack(fill="x", padx=10)
        listing = tk.Listbox(win, height=9)
        listing.pack(fill="both", expand=True, padx=10, pady=8)

        def refresh():
            listing.delete(0, "end")
            for note in get_notes():
                listing.insert("end", f"{note['id']} | {note['topic']} | {note['title']}")

        def save():
            if not title.get().strip() or not body.get("1.0", "end").strip():
                messagebox.showwarning("Notes", "Enter both a title and note.")
                return
            add_note(self.topic.get(), title.get().strip(), body.get("1.0", "end").strip())
            title.delete(0, "end")
            body.delete("1.0", "end")
            refresh()

        def remove():
            selected = listing.curselection()
            if not selected:
                return
            note_id = int(listing.get(selected[0]).split("|")[0].strip())
            delete_note(note_id)
            refresh()

        row = tk.Frame(win)
        row.pack(pady=5)
        ttk.Button(row, text="Save Note", command=save).pack(side="left", padx=4)
        ttk.Button(row, text="Delete Selected", command=remove).pack(side="left", padx=4)
        refresh()

    def show_progress(self):
        p = get_progress()
        self._show(
            "Learning Progress\n\n"
            f"Completed topics: {p['completed_count']} / {p['total_topics']}\n"
            f"Quiz attempts: {p['quiz_attempts']}\n"
            f"Questions answered: {p['questions_answered']}\n"
            f"Correct answers: {p['correct_answers']}\n"
            f"Best quiz percentage: {p['best_quiz_percentage']}%\n\n"
            "Completed topic names:\n" + "\n".join("- " + x for x in p["completed_topics"])
        )

    def show_comparison(self):
        data = get_comparison()
        lines = ["DATA STRUCTURE & ALGORITHM COMPARISON", ""]
        for topic, item in data.items():
            lines.append(topic)
            lines.append("Complexity: " + "; ".join(
                f"{k}: {v}" for k, v in item["complexity"].items()
            ))
            lines.append("Applications: " + ", ".join(item["applications"]))
            lines.append("")
        self._show("\n".join(lines))


class QuizWindow(tk.Toplevel):
    def __init__(self, parent, topic, questions):
        super().__init__(parent)
        self.title(topic + " Quiz")
        self.geometry("620x440")
        self.topic = topic
        self.questions = questions
        self.index = 0
        self.score = 0
        self.answered = False
        self.choice = tk.IntVar(value=-1)
        self.question_label = tk.Label(self, text="", wraplength=560,
                                       font=("Arial", 13, "bold"))
        self.question_label.pack(anchor="w", padx=18, pady=18)
        self.options_frame = tk.Frame(self)
        self.options_frame.pack(fill="x", padx=18)
        self.feedback = tk.Label(self, text="", wraplength=560, fg="#334155")
        self.feedback.pack(anchor="w", padx=18, pady=12)
        self.next_button = ttk.Button(self, text="Check Answer", command=self.check)
        self.next_button.pack(pady=10)
        self.load_question()

    def load_question(self):
        self.answered = False
        self.choice.set(-1)
        q = self.questions[self.index]
        self.question_label.config(text=f"Question {self.index+1}/{len(self.questions)}\n\n{q['question']}")
        for child in self.options_frame.winfo_children():
            child.destroy()
        for i, option in enumerate(q["options"]):
            ttk.Radiobutton(self.options_frame, text=option, variable=self.choice,
                            value=i).pack(anchor="w", pady=5)
        self.feedback.config(text="")
        self.next_button.config(text="Check Answer")

    def check(self):
        if not self.answered:
            selected = self.choice.get()
            if selected < 0:
                messagebox.showinfo("Quiz", "Please select an answer.")
                return
            result = check_answer(self.questions[self.index], selected)
            if result["correct"]:
                self.score += 1
                prefix = "Correct!"
            else:
                correct_text = self.questions[self.index]["options"][result["correct_index"]]
                prefix = "Not quite. Correct answer: " + correct_text
            self.feedback.config(text=prefix + "\n" + result["explanation"])
            self.answered = True
            self.next_button.config(text="Next Question" if self.index < len(self.questions)-1 else "Finish Quiz")
        else:
            self.index += 1
            if self.index >= len(self.questions):
                save_quiz_result(self.topic, self.score, len(self.questions))
                messagebox.showinfo("Quiz Complete", f"Your score: {self.score}/{len(self.questions)}")
                self.destroy()
            else:
                self.load_question()
