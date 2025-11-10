import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Login Window")
root.geometry("800x600")
root.configure(bg="#d9f2ff")

tk.Label(root, text="Login", font=("Arial",14,"bold"), bg="#d9f2ff").pack(pady=20)

tk.Label(root, text="Username:", bg="#d9f2ff").pack()
user = tk.Entry(root, width=40)
user.pack(pady=5)

tk.Label(root, text="Password:", bg="#d9f2ff").pack()
pwd = tk.Entry(root, show="*", width=40)
pwd.pack(pady=5)

def login():
    if user.get()=="admin" and pwd.get()=="1234":
        messagebox.showinfo("Login", "Success")
    else:
        messagebox.showerror("Login", "Invalid")

tk.Button(root, text="Login", command=login).pack(pady=15)
root.mainloop()
