import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime

FILE_NAME = "tasks.txt"

# ---------- FUNCTIONS ----------

def load_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                task_list.insert(tk.END, line.strip())
    except:
        pass

def save_tasks():
    with open(FILE_NAME, "w") as file:
        tasks = task_list.get(0, tk.END)
        for task in tasks:
            file.write(task + "\n")

def add_task():
    task = task_entry.get()
    date = date_entry.get()
    priority = priority_box.get()

    if task == "" or date == "":
        messagebox.showwarning("Warning", "Please fill all fields")
        return

    final_task = f"{task} | Due: {date} | Priority: {priority} | Status: Pending"
    task_list.insert(tk.END, final_task)

    task_entry.delete(0, tk.END)
    date_entry.delete(0, tk.END)

    save_tasks()

def delete_task():
    try:
        task_list.delete(task_list.curselection())
        save_tasks()
    except:
        messagebox.showwarning("Warning", "Select a task to delete")

def mark_done():
    try:
        index = task_list.curselection()[0]
        task = task_list.get(index)

        if "Completed" in task:
            return

        updated = task.replace("Pending", "Completed")
        task_list.delete(index)
        task_list.insert(index, "✔ " + updated)
        save_tasks()
    except:
        messagebox.showwarning("Warning", "Select a task")

# ---------- UI ----------

root = tk.Tk()
root.title("Smart Student Task Manager")
root.geometry("520x550")
root.config(bg="#1e1e2f")

title = tk.Label(root, text="🚀 Smart Student Task Manager", font=("Arial", 18, "bold"),
                 bg="#1e1e2f", fg="white")
title.pack(pady=10)

frame = tk.Frame(root, bg="#1e1e2f")
frame.pack(pady=10)

tk.Label(frame, text="Task:", fg="white", bg="#1e1e2f").grid(row=0, column=0, padx=5, pady=5)
task_entry = tk.Entry(frame, width=30)
task_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame, text="Due Date (DD-MM-YYYY):", fg="white", bg="#1e1e2f").grid(row=1, column=0, padx=5, pady=5)
date_entry = tk.Entry(frame, width=30)
date_entry.grid(row=1, column=1, padx=5, pady=5)

tk.Label(frame, text="Priority:", fg="white", bg="#1e1e2f").grid(row=2, column=0, padx=5, pady=5)
priority_box = ttk.Combobox(frame, values=["High", "Medium", "Low"], state="readonly", width=27)
priority_box.set("Medium")
priority_box.grid(row=2, column=1, padx=5, pady=5)

task_list = tk.Listbox(root, font=("Arial", 11), width=60, height=14)
task_list.pack(pady=15)

btn_frame = tk.Frame(root, bg="#1e1e2f")
btn_frame.pack(pady=10)

add_btn = tk.Button(btn_frame, text="Add Task", width=12, command=add_task, bg="#00adb5", fg="white")
add_btn.grid(row=0, column=0, padx=5)

done_btn = tk.Button(btn_frame, text="Mark Done", width=12, command=mark_done, bg="#4caf50", fg="white")
done_btn.grid(row=0, column=1, padx=5)

del_btn = tk.Button(btn_frame, text="Delete Task", width=12, command=delete_task, bg="#f44336", fg="white")
del_btn.grid(row=0, column=2, padx=5)

load_tasks()

root.mainloop()
