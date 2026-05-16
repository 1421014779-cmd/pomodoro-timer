import tkinter as tk
from tkinter import messagebox

WORK_MINUTES = 25
BREAK_MINUTES = 5
FONT_FAMILY = ("Arial", 12)
FONT_BOLD = ("Arial", 16, "bold")
FONT_TIMER = ("Arial", 48, "bold")

COLORS = {
    "work": {"fg": "#e74c3c", "bg": "#ffebee"},
    "break": {"fg": "#27ae60", "bg": "#e8f5e9"},
}

BUTTONS = [
    ("开始", "toggle_timer", "#27ae60"),
    ("重置", "reset_timer", "#95a5a6"),
    ("切换模式", "switch_mode", "#3498db"),
]

PAUSE_COLOR = "#f39c12"


class PomodoroTimer:
    def __init__(self, root):
        self.root = root
        self.root.title("番茄时钟")
        self.root.geometry("400x350")
        self.root.resizable(False, False)
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

        self.work_time = WORK_MINUTES * 60
        self.break_time = BREAK_MINUTES * 60
        self.current_time = self.work_time
        self.is_running = False
        self.is_work_mode = True
        self.timer_id = None
        self.pomodoro_count = 0

        self.create_widgets()
        self.update_display()
        self.apply_theme()

    def create_widgets(self):
        self.mode_label = tk.Label(self.root, font=FONT_BOLD)
        self.mode_label.pack(pady=20)

        self.count_label = tk.Label(self.root, font=("Arial", 10), fg="#6b7280")
        self.count_label.pack(pady=5)

        self.time_label = tk.Label(self.root, font=FONT_TIMER)
        self.time_label.pack(pady=10)

        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=20)

        self.buttons = {}
        for col, (text, command_name, bg) in enumerate(BUTTONS):
            btn = tk.Button(
                button_frame,
                text=text,
                font=FONT_FAMILY,
                width=10,
                command=getattr(self, command_name),
                bg=bg,
                fg="white",
            )
            btn.grid(row=0, column=col, padx=5)
            self.buttons[command_name] = btn

        self.start_button = self.buttons["toggle_timer"]

    def apply_theme(self):
        mode = "work" if self.is_work_mode else "break"
        self.mode_label.config(
            text="工作时间" if self.is_work_mode else "休息时间",
            fg=COLORS[mode]["fg"],
        )
        self.root.config(bg=COLORS[mode]["bg"])

    def update_display(self):
        minutes = self.current_time // 60
        seconds = self.current_time % 60
        self.time_label.config(text=f"{minutes:02d}:{seconds:02d}")
        self.count_label.config(text=f"今日完成: {self.pomodoro_count} 个番茄")

    def toggle_timer(self):
        if self.is_running:
            self.pause_timer()
        else:
            self.start_timer()

    def start_timer(self):
        self.is_running = True
        self.start_button.config(text="暂停", bg=PAUSE_COLOR)
        self.countdown()

    def pause_timer(self):
        if not self.is_running:
            return
        self.is_running = False
        self.start_button.config(text="开始", bg=BUTTONS[0][2])
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None

    def reset_timer(self):
        self.pause_timer()
        self.current_time = self.work_time if self.is_work_mode else self.break_time
        self.update_display()

    def switch_mode(self):
        self.pause_timer()
        self.is_work_mode = not self.is_work_mode
        self.current_time = self.work_time if self.is_work_mode else self.break_time
        self.apply_theme()
        self.update_display()

    def countdown(self):
        if not self.is_running:
            return
        if self.current_time > 0:
            self.current_time -= 1
            self.update_display()
            self.timer_id = self.root.after(1000, self.countdown)
        else:
            self.timer_complete()

    def timer_complete(self):
        self.pause_timer()
        if self.is_work_mode:
            self.pomodoro_count += 1
            messagebox.showinfo("番茄时钟", "工作时间结束！休息一下吧！")
        else:
            messagebox.showinfo("番茄时钟", "休息时间结束！准备开始工作！")
        self.switch_mode()

    def on_close(self):
        self.pause_timer()
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = PomodoroTimer(root)
    root.mainloop()
