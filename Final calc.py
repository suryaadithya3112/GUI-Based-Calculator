import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
from datetime import datetime

HISTORY_FILE = Path("calc_history.txt")


class Calculator(tk.Tk):
    """A simple GUI calculator app with persistent history."""

    def __init__(self):
        super().__init__()
        self.title("Calculator")
        self.resizable(True, True)
        self.expression: str = ""
        self.history = self._load_history()
        timestamp = datetime.now().strftime("[%Y-%m-%d  %H:%M:%S]")
        line = f"{timestamp} "
        # this is to keep the text in memory
        # self.history.append(line)
        self._add_to_history(line)
        self._create_widgets()

    # ------------------------------------------------------------------
    # UI SETUP
    # ------------------------------------------------------------------
    def _create_widgets(self):
        """Create the display, calculator buttons, and History button."""
        style = ttk.Style(self)
        style.configure("TButton", font=("Helvetica", 16), padding=10)
        style.configure("TEntry", font=("Helvetica", 24))

        # Display where the expression / result shows
        self.entry_var = tk.StringVar()
        entry = ttk.Entry(
            self,
            textvariable=self.entry_var,
            justify="center",
            font=("Helvetica", 24),
        )
        entry.grid(row=0, column=0, columnspan=4,
                   sticky="nsew", padx=5, pady=5)

        # Button layout: (text, row, column [, colspan])
        buttons = [
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
            ("0", 4, 0), (".", 4, 1), ("C", 4, 2), ("+", 4, 3),
            ("(", 5, 0, 2), (")", 5, 2, 2),
            ("=", 6, 0), ("**", 6, 1), ("**(1/2)", 6, 2), ("**2", 6, 3),
            ("History", 7, 0, 4),
        ]

        for button in buttons:
            text, row, col, *rest = button
            colspan = rest[0] if rest else 1
            if text == "=":
                command = self._on_equals
            elif text == "History":
                command = self._show_history
            else:
                def command(ch=text): return self._on_click(ch)
            btn = ttk.Button(self, text=text, command=command)
            btn.grid(row=row, column=col, columnspan=colspan,
                     sticky="nsew", padx=3, pady=3)

        # Make the grid expand with the window
        for i in range(8):
            self.rowconfigure(i, weight=1)
        for j in range(4):
            self.columnconfigure(j, weight=1)

    # ------------------------------------------------------------------
    # EVENT HANDLERS
    # ------------------------------------------------------------------

    def _on_click(self, char: str):

        if char == "C":
            self.expression = ""
        else:
            self.expression += char
        self.entry_var.set(self.expression)

    def _on_equals(self):

        try:
            result = str(eval(self.expression))
            self.entry_var.set(result)
            self._add_to_history(f"{self.expression} = {result}")
            self.expression = result
        except Exception:
            self.entry_var.set("Error")
            self.expression = ""

    # ------------------------------------------------------------------
    # HISTORY MANAGEMENT
    # ------------------------------------------------------------------

    def _add_to_history(self, record: str):

        line = f" {record}"
        # this is to keep the text in memory
        self.history.append(line)
        try:
            # utf= Unicode Transformation Format
            with HISTORY_FILE.open("a", encoding="utf-8") as f:
                f.write(line + "\n")  # append or add to the file
        except OSError:
            messagebox.showwarning(
                "Warning", "Couldn't write to history file.")

    def _load_history(self):

        if HISTORY_FILE.exists():
            return HISTORY_FILE.read_text(encoding="utf-8").splitlines()
        return []

    def _show_history(self):

        if not self.history:
            messagebox.showinfo("History", "No calculations yet.")
            return

        win = tk.Toplevel(self)
        win.title("History")
        win.geometry("320x400")
        listbox = tk.Listbox(win, font=("Consolas", 14))
        listbox.pack(fill="both", expand=True, padx=10, pady=10)

        # Show newest first
        for record in reversed(self.history):
            listbox.insert("end", record)


# ------------------------------------------------------------------
# RUN THE APP
# ------------------------------------------------------------------
if __name__ == "__main__":
    Calculator().mainloop()
