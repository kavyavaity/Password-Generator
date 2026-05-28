import tkinter as tk
from tkinter import messagebox
import random
import string
import pyperclip

# Generate Password Function
def generate_password():

    try:
        length = int(length_entry.get())

        if length <= 0:
            messagebox.showerror("Error", "Enter valid password length")
            return

        characters = ""

        if uppercase_var.get():
            characters += string.ascii_uppercase

        if lowercase_var.get():
            characters += string.ascii_lowercase

        if numbers_var.get():
            characters += string.digits

        if symbols_var.get():
            characters += string.punctuation

        if characters == "":
            messagebox.showerror("Error", "Select at least one option")
            return

        password = "".join(random.choice(characters) for _ in range(length))

        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)

        check_strength(password)

    except:
        messagebox.showerror("Error", "Please enter valid input")


# Password Strength Checker
def check_strength(password):

    strength = "Weak"
    color = "red"

    if len(password) >= 8:
        strength = "Medium"
        color = "orange"

    if (
        len(password) >= 12
        and any(char.isdigit() for char in password)
        and any(char in string.punctuation for char in password)
    ):
        strength = "Strong"
        color = "green"

    strength_label.config(
        text=f"Strength: {strength}",
        fg=color
    )


# Copy Password Function
def copy_password():

    password = password_entry.get()

    if password == "":
        messagebox.showwarning("Warning", "Generate password first")
        return

    pyperclip.copy(password)

    messagebox.showinfo("Copied", "Password copied to clipboard")


# Main Window
root = tk.Tk()
root.title("Advanced Password Generator")
root.geometry("500x600")
root.config(bg="#1e1e1e")

# Title
title = tk.Label(
    root,
    text="Password Generator",
    font=("Helvetica", 24, "bold"),
    bg="#1e1e1e",
    fg="white"
)

title.pack(pady=20)

# Password Length
length_label = tk.Label(
    root,
    text="Password Length",
    font=("Helvetica", 14),
    bg="#1e1e1e",
    fg="white"
)

length_label.pack(pady=10)

length_entry = tk.Entry(
    root,
    font=("Helvetica", 14),
    justify="center"
)

length_entry.pack(pady=10)

# Options
uppercase_var = tk.BooleanVar(value=True)
lowercase_var = tk.BooleanVar(value=True)
numbers_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)

uppercase_check = tk.Checkbutton(
    root,
    text="Include Uppercase",
    variable=uppercase_var,
    font=("Helvetica", 12),
    bg="#1e1e1e",
    fg="white",
    selectcolor="#333333"
)

uppercase_check.pack(pady=5)

lowercase_check = tk.Checkbutton(
    root,
    text="Include Lowercase",
    variable=lowercase_var,
    font=("Helvetica", 12),
    bg="#1e1e1e",
    fg="white",
    selectcolor="#333333"
)

lowercase_check.pack(pady=5)

numbers_check = tk.Checkbutton(
    root,
    text="Include Numbers",
    variable=numbers_var,
    font=("Helvetica", 12),
    bg="#1e1e1e",
    fg="white",
    selectcolor="#333333"
)

numbers_check.pack(pady=5)

symbols_check = tk.Checkbutton(
    root,
    text="Include Symbols",
    variable=symbols_var,
    font=("Helvetica", 12),
    bg="#1e1e1e",
    fg="white",
    selectcolor="#333333"
)

symbols_check.pack(pady=5)

# Generate Button
generate_button = tk.Button(
    root,
    text="Generate Password",
    font=("Helvetica", 14, "bold"),
    bg="#4CAF50",
    fg="white",
    padx=10,
    pady=5,
    command=generate_password
)

generate_button.pack(pady=20)

# Password Entry
password_entry = tk.Entry(
    root,
    font=("Helvetica", 16),
    width=25,
    justify="center"
)

password_entry.pack(pady=15)

# Copy Button
copy_button = tk.Button(
    root,
    text="Copy Password",
    font=("Helvetica", 12, "bold"),
    bg="#2196F3",
    fg="white",
    padx=10,
    pady=5,
    command=copy_password
)

copy_button.pack(pady=10)

# Strength Label
strength_label = tk.Label(
    root,
    text="Strength: ",
    font=("Helvetica", 16, "bold"),
    bg="#1e1e1e",
    fg="white"
)

strength_label.pack(pady=20)

# Run App
root.mainloop()