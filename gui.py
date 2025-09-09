import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path
from organizer import organize_files
import ttkbootstrap as tb

class FileOrganizerApp(tb.Window):
    def __init__(self):
        super().__init__(themename="superhero")
        self.title("📂 Universal File Organizer")
        self.geometry("700x500")

        # Path selection
        frame = ttk.Frame(self, padding=10)
        frame.pack(fill="x")

        self.path_var = tk.StringVar()
        path_entry = ttk.Entry(frame, textvariable=self.path_var, width=50)
        path_entry.pack(side="left", padx=5)

        browse_btn = ttk.Button(frame, text="Browse", command=self.browse_folder)
        browse_btn.pack(side="left", padx=5)

        organize_btn = ttk.Button(frame, text="Organize Files", bootstyle="success", command=self.run_organizer)
        organize_btn.pack(side="left", padx=5)

        # Results table
        self.tree = ttk.Treeview(self, columns=("File", "Destination"), show="headings")
        self.tree.heading("File", text="File")
        self.tree.heading("Destination", text="Destination")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

    def browse_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.path_var.set(folder)

    def run_organizer(self):
        path = Path(self.path_var.get())
        if not path.exists():
            messagebox.showerror("Error", f"Path does not exist: {path}")
            return

        try:
            results = organize_files(path, dry_run=False)
        except Exception as e:
            messagebox.showerror("Error", str(e))
            return

        # Clear table
        for row in self.tree.get_children():
            self.tree.delete(row)

        # Insert results
        for file, dest in results:
            self.tree.insert("", "end", values=(file, dest))

        messagebox.showinfo("Success", "Files organized successfully!")

if __name__ == "__main__":
    app = FileOrganizerApp()
    app.mainloop()
