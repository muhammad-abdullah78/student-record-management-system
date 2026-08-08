import tkinter as tk
from tkinter import messagebox, ttk
import os

DATA_FILE = "student_data.txt"

class StudentRecordSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Record Management System")
        self.root.geometry("800x550")
        self.root.config(bg="#f0f2f5")

        self.roll_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.dept_var = tk.StringVar()
        self.cgpa_var = tk.StringVar()

        title = tk.Label(self.root, text="Student Record Management System", font=("Arial", 20, "bold"), bg="#1e3d59", fg="white", pady=10)
        title.pack(fill=tk.X)

        main_frame = tk.Frame(self.root, bg="#f0f2f5", padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        left_frame = tk.LabelFrame(main_frame, text=" Student Details ", font=("Arial", 12, "bold"), bg="white", fg="#1e3d59", padx=15, pady=15)
        left_frame.place(x=10, y=10, width=320, height=430)

        tk.Label(left_frame, text="Roll No:", font=("Arial", 10, "bold"), bg="white").grid(row=0, column=0, sticky="w", pady=10)
        tk.Entry(left_frame, textvariable=self.roll_var, font=("Arial", 10), bd=2, relief=tk.GROOVE).grid(row=0, column=1, pady=10)

        tk.Label(left_frame, text="Name:", font=("Arial", 10, "bold"), bg="white").grid(row=1, column=0, sticky="w", pady=10)
        tk.Entry(left_frame, textvariable=self.name_var, font=("Arial", 10), bd=2, relief=tk.GROOVE).grid(row=1, column=1, pady=10)

        tk.Label(left_frame, text="Department:", font=("Arial", 10, "bold"), bg="white").grid(row=2, column=0, sticky="w", pady=10)
        tk.Entry(left_frame, textvariable=self.dept_var, font=("Arial", 10), bd=2, relief=tk.GROOVE).grid(row=2, column=1, pady=10)

        tk.Label(left_frame, text="CGPA:", font=("Arial", 10, "bold"), bg="white").grid(row=3, column=0, sticky="w", pady=10)
        tk.Entry(left_frame, textvariable=self.cgpa_var, font=("Arial", 10), bd=2, relief=tk.GROOVE).grid(row=3, column=1, pady=10)

        btn_frame = tk.Frame(left_frame, bg="white")
        btn_frame.place(x=10, y=220, width=270, height=150)

        tk.Button(btn_frame, text="Add Student", command=self.add_student, bg="#17b978", fg="white", font=("Arial", 10, "bold"), width=12, bd=0, cursor="hand2").grid(row=0, column=0, padx=5, pady=5)
        tk.Button(btn_frame, text="Clear Form", command=self.clear_fields, bg="#ff6e40", fg="white", font=("Arial", 10, "bold"), width=12, bd=0, cursor="hand2").grid(row=0, column=1, padx=5, pady=5)
        tk.Button(btn_frame, text="Delete Record", command=self.delete_student, bg="#ff2e63", fg="white", font=("Arial", 10, "bold"), width=12, bd=0, cursor="hand2").grid(row=1, column=0, padx=5, pady=5)
        tk.Button(btn_frame, text="Exit", command=self.root.destroy, bg="#393e46", fg="white", font=("Arial", 10, "bold"), width=12, bd=0, cursor="hand2").grid(row=1, column=1, padx=5, pady=5)

        right_frame = tk.Frame(main_frame, bg="white", bd=2, relief=tk.GROOVE)
        right_frame.place(x=340, y=10, width=410, height=430)

        scroll_y = tk.Scrollbar(right_frame, orient=tk.VERTICAL)
        self.student_table = ttk.Treeview(right_frame, columns=("roll", "name", "dept", "cgpa"), yscrollcommand=scroll_y.set)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_y.config(command=self.student_table.yview)

        self.student_table.heading("roll", text="Roll No")
        self.student_table.heading("name", text="Name")
        self.student_table.heading("dept", text="Department")
        self.student_table.heading("cgpa", text="CGPA")

        self.student_table['show'] = 'headings'
        self.student_table.column("roll", width=80)
        self.student_table.column("name", width=120)
        self.student_table.column("dept", width=100)
        self.student_table.column("cgpa", width=60)

        self.student_table.pack(fill=tk.BOTH, expand=True)
        self.student_table.bind("<ButtonRelease-1>", self.get_cursor)

        self.fetch_data()

    def add_student(self):
        roll = self.roll_var.get().strip()
        name = self.name_var.get().strip()
        dept = self.dept_var.get().strip()
        cgpa = self.cgpa_var.get().strip()

        if roll == "" or name == "" or dept == "" or cgpa == "":
            messagebox.showerror("Error", "تمام خانے پر کرنا ضروری ہے!")
            return

        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as f:
                for line in f:
                    if line.split(",")[0] == roll:
                        messagebox.showerror("Error", "یہ رول نمبر پہلے سے موجود ہے!")
                        return

        with open(DATA_FILE, "a") as f:
            f.write(f"{roll},{name},{dept},{cgpa}\n")

        messagebox.showinfo("Success", "اسٹوڈنٹ کا ڈیٹا محفوظ ہو گیا!")
        self.fetch_data()
        self.clear_fields()

    def fetch_data(self):
        self.student_table.delete(*self.student_table.get_children())
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as f:
                for line in f:
                    data = line.strip().split(",")
                    if len(data) == 4:
                        self.student_table.insert("", tk.END, values=data)

    def clear_fields(self):
        self.roll_var.set("")
        self.name_var.set("")
        self.dept_var.set("")
        self.cgpa_var.set("")

    def get_cursor(self, ev):
        cursor_row = self.student_table.focus()
        contents = self.student_table.item(cursor_row)
        row = contents['values']
        if row:
            self.roll_var.set(row[0])
            self.name_var.set(row[1])
            self.dept_var.set(row[2])
            self.cgpa_var.set(row[3])

    def delete_student(self):
        roll = self.roll_var.get().strip()
        if roll == "":
            messagebox.showerror("Error", "حذف کرنے کے لیے ٹیبل سے اسٹوڈنٹ سلیکٹ کریں۔")
            return

        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as f:
                lines = f.readlines()
            
            with open(DATA_FILE, "w") as f:
                for line in lines:
                    if line.split(",")[0] != roll:
                        f.write(line)

            messagebox.showinfo("Success", "ریکارڈ حذف ہو گیا ہے۔")
            self.fetch_data()
            self.clear_fields()

if __name__ == "__main__":
    root = tk.Tk()
    obj = StudentRecordSystem(root)
    root.mainloop()