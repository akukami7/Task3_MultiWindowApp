
import tkinter as tk
from tkinter import ttk, messagebox

class Child(tk.Toplevel):
    def __init__(self, master, initial_text, on_submit):
        super().__init__(master)
        self.title("Child Window")
        self.on_submit = on_submit
        ttk.Label(self, text="Получили из главного окна:").pack(padx=10, pady=5)
        self.in_lbl = ttk.Label(self, text=initial_text, foreground="blue")
        self.in_lbl.pack(padx=10, pady=5)

        ttk.Label(self, text="Ответ для главного окна:").pack(padx=10, pady=5)
        self.var = tk.StringVar()
        ttk.Entry(self, textvariable=self.var, width=40).pack(padx=10, pady=5)
        ttk.Button(self, text="Отправить назад", command=self.submit).pack(padx=10, pady=10)

    def submit(self):
        text = self.var.get().strip()
        self.on_submit(text)
        self.destroy()

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("MultiWindow Demo")
        ttk.Label(self, text="Введите текст и отправьте в дочернее окно:").pack(padx=10, pady=5)
        self.var = tk.StringVar()
        ttk.Entry(self, textvariable=self.var, width=40).pack(padx=10, pady=5)
        ttk.Button(self, text="Открыть Child", command=self.open_child).pack(padx=10, pady=10)
        self.back_var = tk.StringVar()
        ttk.Label(self, text="Ответ от дочернего окна:").pack(padx=10, pady=5)
        ttk.Label(self, textvariable=self.back_var, foreground="green").pack(padx=10, pady=5)

    def open_child(self):
        text = self.var.get().strip()
        if not text:
            messagebox.showinfo("Info", "Введите текст в главном окне.")
            return
        Child(self, text, self.on_child_submit)

    def on_child_submit(self, data):
        self.back_var.set(data)

if __name__ == "__main__":
    App().mainloop()
