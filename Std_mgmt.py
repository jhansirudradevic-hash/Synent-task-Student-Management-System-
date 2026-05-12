import tkinter as tk
from tkinter import ttk, messagebox
import json, os

FILE = "students.json"

# ---------- Data ----------
def load_data():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

# ---------- Functions ----------
def refresh_table(data=None):
    for row in tree.get_children():
        tree.delete(row)
    students = data if data else load_data()
    for s in students:
        tree.insert("", "end", values=(s["id"], s["name"], s["age"], s["course"]))

def clear_fields():
    for e in (e_id, e_name, e_age, e_course):
        e.delete(0, tk.END)

# ---------- ADD ----------
def add_student():
    data = load_data()
    sid = e_id.get().strip()

    if not sid:
        messagebox.showerror("Error", "ID is required")
        return

    for s in data:
        if str(s["id"]).strip() == sid:
            messagebox.showerror("Error", "Student ID already exists!")
            return

    data.append({
        "id": sid,
        "name": e_name.get().strip(),
        "age": e_age.get().strip(),
        "course": e_course.get().strip()
    })

    save_data(data)
    refresh_table()
    status("Student Added ✅")
    clear_fields()

# ---------- UPDATE ----------
def update_student():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Warning", "Select a record first")
        return

    sid = str(tree.item(selected[0])["values"][0]).strip()
    data = load_data()

    updated = False
    for i in range(len(data)):
        if str(data[i]["id"]).strip() == sid:
            data[i]["name"] = e_name.get().strip()
            data[i]["age"] = e_age.get().strip()
            data[i]["course"] = e_course.get().strip()
            updated = True
            break

    if not updated:
        messagebox.showerror("Error", "Update failed! ID not found.")
        return

    save_data(data)
    refresh_table()
    status("Updated Successfully ✏️")
    clear_fields()

# ---------- DELETE ----------
def delete_student():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Warning", "Select a record first")
        return

    sid = str(tree.item(selected[0])["values"][0]).strip()

    confirm = messagebox.askyesno("Confirm", "Delete this student?")
    if not confirm:
        return

    data = load_data()
    data = [s for s in data if str(s["id"]).strip() != sid]

    save_data(data)
    refresh_table()
    status("Deleted 🗑️")
    clear_fields()

# ---------- SELECT ----------
def select_row(event):
    selected = tree.selection()
    if selected:
        values = tree.item(selected[0])["values"]
        clear_fields()
        e_id.insert(0, values[0])
        e_name.insert(0, values[1])
        e_age.insert(0, values[2])
        e_course.insert(0, values[3])

# ---------- SEARCH ----------
def search():
    keyword = search_entry.get().strip().lower()
    data = load_data()
    filtered = [s for s in data if keyword in s["name"].lower()]
    refresh_table(filtered)

# ---------- STATUS ----------
def status(msg):
    status_label.config(text=msg)

# ---------- UI ----------
root = tk.Tk()
root.title("Student Manager Pro")
root.geometry("900x550")
root.configure(bg="#121212")

# Sidebar
sidebar = tk.Frame(root, bg="#1f1f2e", width=200)
sidebar.pack(side="left", fill="y")

tk.Label(sidebar, text="🎓 MENU", fg="white", bg="#1f1f2e",
         font=("Segoe UI", 14, "bold")).pack(pady=20)

tk.Button(sidebar, text="Refresh", command=lambda: refresh_table(),
          bg="#3a86ff", fg="white", width=15).pack(pady=10)

tk.Button(sidebar, text="Clear Fields", command=clear_fields,
          bg="#8338ec", fg="white", width=15).pack(pady=10)

# Main
main = tk.Frame(root, bg="#121212")
main.pack(side="right", fill="both", expand=True)

tk.Label(main, text="Student Management System",
         font=("Segoe UI", 18, "bold"),
         fg="white", bg="#121212").pack(pady=10)

# Search
search_frame = tk.Frame(main, bg="#121212")
search_frame.pack()

search_entry = tk.Entry(search_frame, width=30)
search_entry.pack(side="left", padx=5)

tk.Button(search_frame, text="Search 🔍", command=search,
          bg="#06d6a0").pack(side="left")

# Form
form = tk.Frame(main, bg="#121212")
form.pack(pady=10)

def field(label, row):
    tk.Label(form, text=label, fg="white",
             bg="#121212").grid(row=row, column=0, pady=5)
    e = tk.Entry(form)
    e.grid(row=row, column=1, pady=5)
    return e

e_id = field("ID", 0)
e_name = field("Name", 1)
e_age = field("Age", 2)
e_course = field("Course", 3)

# Buttons
btns = tk.Frame(main, bg="#121212")
btns.pack(pady=10)

tk.Button(btns, text="Add", bg="#06d6a0", width=10, command=add_student).grid(row=0, column=0, padx=5)
tk.Button(btns, text="Update", bg="#118ab2", width=10, command=update_student).grid(row=0, column=1, padx=5)
tk.Button(btns, text="Delete", bg="#ef476f", width=10, command=delete_student).grid(row=0, column=2, padx=5)

# Table
style = ttk.Style()
style.theme_use("default")

style.configure("Treeview",
                background="#1e1e2f",
                foreground="white",
                rowheight=25,
                fieldbackground="#1e1e2f")

tree = ttk.Treeview(main, columns=("ID","Name","Age","Course"), show="headings")

for col in ("ID","Name","Age","Course"):
    tree.heading(col, text=col)
    tree.column(col, anchor="center")

tree.pack(fill="both", expand=True, padx=20, pady=10)
tree.bind("<ButtonRelease-1>", select_row)

# Status
status_label = tk.Label(main, text="", fg="#06d6a0", bg="#121212")
status_label.pack()

refresh_table()
root.mainloop()
