from tkinter import *
from tkinter import messagebox
import json
import os

# ------------------ FILE SETTINGS ------------------
FILE_NAME = "tasks.json"

# ------------------ FUNCTIONS ------------------

def load_tasks():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                tasks = json.load(file)

            for task in tasks:
                task_listbox.insert(END, task)

        except:
            pass


def save_tasks():
    tasks = list(task_listbox.get(0, END))

    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file)


def add_task():
    task = task_entry.get().strip()

    if task == "":
        messagebox.showwarning("Warning", "Please enter a task.")
        return

    task_listbox.insert(END, task)
    task_entry.delete(0, END)

    save_tasks()


def delete_task():
    selected = task_listbox.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Select a task first.")
        return

    task_listbox.delete(selected[0])

    save_tasks()


def mark_completed(event=None):
    selected = task_listbox.curselection()

    if not selected:
        return

    index = selected[0]
    task = task_listbox.get(index)

    if not task.startswith("✔ "):
        task_listbox.delete(index)
        task_listbox.insert(index, "✔ " + task)

    save_tasks()


def clear_all():
    if messagebox.askyesno("Confirm", "Delete all tasks?"):
        task_listbox.delete(0, END)
        save_tasks()


# ------------------ WINDOW ------------------

root = Tk()
root.title("To-Do List")
root.geometry("550x500")
root.resizable(False, False)

# ------------------ HEADING ------------------

title_label = Label(
    root,
    text="TO-DO LIST APPLICATION",
    font=("Arial", 18, "bold")
)

title_label.pack(pady=10)

# ------------------ INPUT FRAME ------------------

input_frame = Frame(root)
input_frame.pack(pady=10)

task_entry = Entry(
    input_frame,
    width=35,
    font=("Arial", 14)
)

task_entry.grid(row=0, column=0, padx=5)

add_btn = Button(
    input_frame,
    text="Add Task",
    width=12,
    command=add_task
)

add_btn.grid(row=0, column=1)

# ------------------ LIST FRAME ------------------

list_frame = Frame(root)
list_frame.pack(pady=10)

scrollbar = Scrollbar(list_frame)

scrollbar.pack(side=RIGHT, fill=Y)

task_listbox = Listbox(
    list_frame,
    width=55,
    height=15,
    font=("Arial", 12),
    selectmode=SINGLE,
    yscrollcommand=scrollbar.set
)

task_listbox.pack()

scrollbar.config(command=task_listbox.yview)

# Double-click task to mark completed
task_listbox.bind("<Double-Button-1>", mark_completed)

# ------------------ BUTTONS ------------------

button_frame = Frame(root)
button_frame.pack(pady=15)

complete_btn = Button(
    button_frame,
    text="Mark Complete",
    width=15,
    command=mark_completed
)

complete_btn.grid(row=0, column=0, padx=5)

delete_btn = Button(
    button_frame,
    text="Delete Task",
    width=15,
    command=delete_task
)

delete_btn.grid(row=0, column=1, padx=5)

clear_btn = Button(
    button_frame,
    text="Clear All",
    width=15,
    command=clear_all
)

clear_btn.grid(row=0, column=2, padx=5)

# ------------------ LOAD SAVED TASKS ------------------

load_tasks()

# ------------------ RUN APP ------------------

root.mainloop()