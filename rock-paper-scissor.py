import random
import tkinter as tk
from tkinter import messagebox, font

"""
rock-paper-scissor.py

Simple Rock-Paper-Scissors GUI using Tkinter.
Plays against the computer, keeps score, and shows results.
"""


OPTIONS = ("Rock", "Paper", "Scissors")
BEATS = {"Rock": "Scissors", "Paper": "Rock", "Scissors": "Paper"}


class RPSApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors")
        self.root.resizable(False, False)
        self._setup_styles()
        self.user_score = 0
        self.comp_score = 0
        self.ties = 0

        self._build_ui()

    def _setup_styles(self):
        self.title_font = font.Font(size=16, weight="bold")
        self.msg_font = font.Font(size=12)
        self.score_font = font.Font(size=12, weight="bold")

    def _build_ui(self):
        top = tk.Frame(self.root, padx=12, pady=8)
        top.pack(fill="x")

        title = tk.Label(top, text="Rock • Paper • Scissors", font=self.title_font)
        title.pack()

        score_frame = tk.Frame(self.root, pady=6)
        score_frame.pack(fill="x")

        self.score_var = tk.StringVar()
        self._update_score_var()
        score_label = tk.Label(score_frame, textvariable=self.score_var, font=self.score_font)
        score_label.pack()

        center = tk.Frame(self.root, padx=12, pady=8)
        center.pack()

        choices_frame = tk.Frame(center)
        choices_frame.pack(pady=(0, 8))

        btn_rock = tk.Button(choices_frame, text="Rock", width=10, command=lambda: self.play("Rock"))
        btn_paper = tk.Button(choices_frame, text="Paper", width=10, command=lambda: self.play("Paper"))
        btn_scissors = tk.Button(choices_frame, text="Scissors", width=10, command=lambda: self.play("Scissors"))

        btn_rock.grid(row=0, column=0, padx=6)
        btn_paper.grid(row=0, column=1, padx=6)
        btn_scissors.grid(row=0, column=2, padx=6)

        self.result_var = tk.StringVar(value="Make your choice")
        result_label = tk.Label(center, textvariable=self.result_var, font=self.msg_font, pady=6)
        result_label.pack()

        self.choices_var = tk.StringVar(value="")
        choices_label = tk.Label(center, textvariable=self.choices_var, font=("TkDefaultFont", 10))
        choices_label.pack()

        bottom = tk.Frame(self.root, pady=8)
        bottom.pack(fill="x")

        reset_btn = tk.Button(bottom, text="Reset", width=10, command=self.reset)
        quit_btn = tk.Button(bottom, text="Quit", width=10, command=self._on_quit)
        reset_btn.pack(side="left", padx=8)
        quit_btn.pack(side="right", padx=8)

        self.root.bind("<r>", lambda e: self.play("Rock"))
        self.root.bind("<p>", lambda e: self.play("Paper"))
        self.root.bind("<s>", lambda e: self.play("Scissors"))
        self.root.bind("<Escape>", lambda e: self._on_quit())

    def _update_score_var(self):
        self.score_var.set(f"You: {self.user_score}    Computer: {self.comp_score}    Ties: {self.ties}")

    def play(self, user_choice):
        comp_choice = random.choice(OPTIONS)
        self.choices_var.set(f"You chose: {user_choice}    Computer chose: {comp_choice}")

        if user_choice == comp_choice:
            self.ties += 1
            self.result_var.set("It's a tie!")
        elif BEATS[user_choice] == comp_choice:
            self.user_score += 1
            self.result_var.set(f"You win! {user_choice} beats {comp_choice}.")
        else:
            self.comp_score += 1
            self.result_var.set(f"You lose! {comp_choice} beats {user_choice}.")

        self._update_score_var()

    def reset(self):
        if messagebox.askyesno("Reset", "Reset scores and start over?"):
            self.user_score = 0
            self.comp_score = 0
            self.ties = 0
            self._update_score_var()
            self.result_var.set("Make your choice")
            self.choices_var.set("")

    def _on_quit(self):
        if messagebox.askokcancel("Quit", "Do you want to quit?"):
            self.root.destroy()


def main():
    root = tk.Tk()
    app = RPSApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()