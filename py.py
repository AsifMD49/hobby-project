import time
import tkinter as tk

BG, CARD, FG = "#14213d", "#ffffff", "#14213d"
GREEN, RED, GREY = "#1b7f4c", "#c0392b", "#5c677d"


def button(parent, text, color, cmd):
    b = tk.Button(parent, text=text, bg=color, fg="white", width=8,
                  font=("Segoe UI", 11, "bold"), relief="flat", command=cmd)
    b.pack(side="left", padx=4)
    return b


class Stopwatch:
    def __init__(self, parent, name):
        self.total = 0.0
        self.started = None  # None means paused

        card = tk.Frame(parent, bg=CARD, padx=16, pady=10)
        card.pack(fill="x", padx=12, pady=6)
        tk.Label(card, text=name, bg=CARD, fg=GREY,
                 font=("Segoe UI", 11)).pack()
        self.display = tk.Label(card, bg=CARD, fg=FG,
                                font=("Consolas", 32, "bold"))
        self.display.pack()
        row = tk.Frame(card, bg=CARD)
        row.pack()
        self.toggle_btn = button(row, "Start", GREEN, self.toggle)
        button(row, "Reset", GREY, self.reset)
        self.refresh()

    def elapsed(self):
        running = time.monotonic() - self.started if self.started is not None else 0
        return self.total + running

    def toggle(self):
        if self.started is None:
            self.started = time.monotonic()
            self.toggle_btn.config(text="Pause", bg=RED)
        else:
            self.total = self.elapsed()
            self.started = None
            self.toggle_btn.config(text="Start", bg=GREEN)
        self.refresh()

    def reset(self):
        if self.started is not None:
            self.toggle()
        self.total = 0.0
        self.refresh()

    def refresh(self):
        cs = int(self.elapsed() * 100)
        s, cs = divmod(cs, 100)
        m, s = divmod(s, 60)
        h, m = divmod(m, 60)
        self.display.config(text=f"{h:02}:{m:02}:{s:02}.{cs:02}")


root = tk.Tk()
root.title("Triple Stopwatch")
root.configure(bg=BG, pady=6)
root.resizable(False, False)
watches = [Stopwatch(root, f"Stopwatch {i}") for i in (1, 2, 3)]

# Keys 1, 2, 3 start or pause each stopwatch
for i, w in enumerate(watches, 1):
    root.bind(str(i), lambda e, w=w: w.toggle())


def tick():
    for w in watches:
        w.refresh()
    root.after(30, tick)


tick()
root.mainloop()