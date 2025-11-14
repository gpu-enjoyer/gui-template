
from   pathlib     import Path

import tkinter     as     tk
import tkinter.ttk as     ttk


class GUI:

    def check_path(self, p: str) -> bool:
        if Path(p).exists(): return True
        return False

    def on_focus_in(self, event):
        self.entry.configure(background='white', foreground='black')
        if self.entry.get() == self.placeholder:
            self.entry.delete(0, 'end')
        self.entry.selection_clear()

    def on_focus_out(self, event):
        val = self.entry.get()
        if not val:
            self.entry.insert(0, self.placeholder)
            self.entry.configure(background='white', foreground='grey')
            return
        if self.check_path(val):
            self.entry.configure(background='green', foreground='black')
        else:
            self.entry.configure(background='red', foreground='black')

    def __init__(self, root: tk.Tk):
        # frame
        self.root = root
        self.root.title("GUI Template")
        self.root.geometry("700x150")
        # grid
        for i in range(2): self.root.grid_rowconfigure(i, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        # rows
        self.row_0 = tk.Frame(root)
        self.row_1 = tk.Frame(root)
        self.row_0.grid(row=0, column=0, padx=30, pady=(15, 5), sticky='nsew')
        self.row_1.grid(row=1, column=0, padx=30, pady=( 5,15), sticky='nsew')
        # widgets
        ## row_0
        self.placeholder = "Placeholder: "
        ### padding for entry
        self.entry_frame = tk.Frame(self.row_0, borderwidth=3, relief=tk.SUNKEN)
        self.entry_frame.pack(fill='both', expand=True)
        self.entry = tk.Entry(self.entry_frame, borderwidth=10, relief=tk.FLAT)
        self.entry.insert(0, self.placeholder)
        self.entry.configure(foreground='grey')
        self.entry.pack(fill='both', expand=True)
        ### check path, insert placeholder
        self.entry.bind('<FocusIn>',  self.on_focus_in )
        self.entry.bind('<FocusOut>', self.on_focus_out)
        ## row_1
        self.button = tk.Button(self.row_1, text="Button")
        self.button.pack(fill='both', expand=True)
