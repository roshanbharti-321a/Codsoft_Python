import random
import string
from tkinter import *
from tkinter import messagebox

# ------------------ Function ------------------
def generate_password():
    try:
        length = int(length_entry.get())

        if length <= 0:
            messagebox.showerror("Error", "Please enter a positive number.")
            return

        characters = string.ascii_letters + string.digits + string.punctuation

        password = "".join(random.choice(characters) for _ in range(length))

        password_entry.config(state="normal")
        password_entry.delete(0, END)
        password_entry.insert(0, password)
        password_entry.config(state="readonly")

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")

# ------------------ Window ------------------
root = Tk()
root.title("Password Generator")
root.geometry("450x250")
root.resizable(False, False)

# ------------------ Heading ------------------
Label(root,
      text="Password Generator",
      font=("Arial", 18, "bold")).pack(pady=10)

# ------------------ Length Input ------------------
Label(root,
      text="Enter Password Length:",
      font=("Arial", 12)).pack()

length_entry = Entry(root, font=("Arial", 12), justify="center")
length_entry.pack(pady=5)

# ------------------ Generate Button ------------------
Button(root,
       text="Generate Password",
       font=("Arial", 12),
       bg="green",
       fg="white",
       command=generate_password).pack(pady=10)

# ------------------ Password Output ------------------
password_entry = Entry(root,
                       font=("Arial", 12),
                       width=35,
                       justify="center",
                       state="readonly")

password_entry.pack(pady=10)

# ------------------ Copy Button ------------------
def copy_password():
    if password_entry.get():
        root.clipboard_clear()
        root.clipboard_append(password_entry.get())
        messagebox.showinfo("Copied", "Password copied to clipboard!")

Button(root,
       text="Copy Password",
       font=("Arial", 11),
       command=copy_password).pack()

# ------------------ Run ------------------
root.mainloop()