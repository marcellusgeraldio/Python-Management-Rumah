import csv
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

class CSVViewerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🏠 Real Estate Data Viewer")
        self.root.geometry("950x500")
        self.root.config(bg="#f3f4f6")

        self.data = []
        self.columns = []
        self.create_ui()

    def create_ui(self):
        # === Frame tombol atas ===
        top_frame = tk.Frame(self.root, bg="#f3f4f6")
        top_frame.pack(fill=tk.X, padx=10, pady=8)

        ttk.Button(top_frame, text="📂 Open CSV", command=self.open_file).pack(side=tk.LEFT, padx=5)
        ttk.Button(top_frame, text="💾 Export Data", command=self.export_data).pack(side=tk.LEFT, padx=5)

        # === Frame Search ===
        search_frame = tk.Frame(top_frame, bg="#f3f4f6")
        search_frame.pack(side=tk.RIGHT)

        self.search_col = ttk.Combobox(search_frame, state="readonly", width=12)
        self.search_col.pack(side=tk.LEFT, padx=5)
        self.search_entry = ttk.Entry(search_frame, width=20)
        self.search_entry.pack(side=tk.LEFT, padx=5)
        ttk.Button(search_frame, text="🔍", command=self.search_data).pack(side=tk.LEFT)

        # === Tabel data ===
        self.tree = ttk.Treeview(self.root, show="headings")
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        style = ttk.Style()
        style.configure("Treeview", font=("Segoe UI", 10), rowheight=25)
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#ddd")

        # Scrollbar
        scroll_y = ttk.Scrollbar(self.tree, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scroll_y.set)
        scroll_y.pack(side="right", fill="y")

    def open_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")])
        if not file_path:
            return

        try:
            with open(file_path, newline='', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile, delimiter=';')
                self.data = list(reader)
                self.columns = reader.fieldnames
        except Exception as e:
            messagebox.showerror("Error", f"Gagal membuka file: {e}")
            return

        self.update_table(self.data)
        self.search_col["values"] = self.columns
        if self.columns:
            self.search_col.current(0)
        messagebox.showinfo("Sukses", f"Berhasil memuat {len(self.data)} baris data.")

    def update_table(self, data):
        self.tree.delete(*self.tree.get_children())

        # Reset kolom
        self.tree["columns"] = self.columns
        for col in self.columns:
            self.tree.heading(col, text=col, command=lambda _col=col: self.sort_column(_col, False))
            self.tree.column(col, width=120, anchor=tk.W)

        # Masukkan data
        for row in data:
            self.tree.insert("", tk.END, values=[row.get(col, "") for col in self.columns])

    def sort_column(self, col, reverse):
        try:
            self.data.sort(key=lambda x: float(x[col]) if x[col].isdigit() else x[col].lower(), reverse=reverse)
        except ValueError:
            self.data.sort(key=lambda x: x[col].lower(), reverse=reverse)
        self.update_table(self.data)
        self.tree.heading(col, command=lambda: self.sort_column(col, not reverse))

    def search_data(self):
        column = self.search_col.get()
        keyword = self.search_entry.get().lower()

        if not column or not keyword:
            messagebox.showwarning("Peringatan", "Isi kolom dan kata kunci pencarian terlebih dahulu!")
            return

        results = [row for row in self.data if keyword in str(row[column]).lower()]
        if results:
            self.update_table(results)
        else:
            messagebox.showinfo("Hasil", "Data tidak ditemukan.")

    def export_data(self):
        if not self.data:
            messagebox.showwarning("Peringatan", "Tidak ada data untuk diekspor.")
            return

        save_path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV Files", "*.csv")])
        if not save_path:
            return

        try:
            with open(save_path, "w", newline='', encoding="utf-8") as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=self.columns, delimiter=';')
                writer.writeheader()
                writer.writerows(self.data)
            messagebox.showinfo("Sukses", f"Data berhasil diekspor ke {save_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Gagal menulis file: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = CSVViewerApp(root)
    root.mainloop()
