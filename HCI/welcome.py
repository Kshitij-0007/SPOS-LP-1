import tkinter as tk
from tkinter import font, messagebox

root = tk.Tk()
root.title("Welcome Portal")
root.geometry("800x600")
root.configure(bg="#d9f2ff")

fnt_title = font.Font(family="Helvetica", size=32, weight="bold")
fnt_btn = font.Font(family="Helvetica", size=16, weight="bold")

frame_welcome = tk.Frame(root, bg="#d9f2ff")
frame_login = tk.Frame(root, bg="#d9f2ff")

for frame in (frame_welcome, frame_login):
    frame.grid(row=0, column=0, sticky="nsew")

def show_frame(frame):
    frame.tkraise()

def login():
    user = entry_user.get()
    pwd = entry_pwd.get()
    if user == "admin" and pwd == "1234":  # simple placeholder credentials
        messagebox.showinfo("Success", f"Welcome, {user}!")
        entry_user.delete(0, tk.END)
        entry_pwd.delete(0, tk.END)
    else:
        messagebox.showerror("Error", "Invalid username or password!")

lbl_welcome = tk.Label(frame_welcome, text="Welcome", font=fnt_title, bg="#d9f2ff")
lbl_welcome.pack(pady=200)

btn_continue = tk.Button(frame_welcome, text="Continue", font=fnt_btn, bg="#6fa3ef", fg="white",
                         padx=20, pady=10, bd=4, relief="raised",
                         command=lambda: show_frame(frame_login))
btn_continue.pack(pady=20)

lbl_login_title = tk.Label(frame_login, text="Login", font=fnt_title, bg="#d9f2ff")
lbl_login_title.pack(pady=50)

tk.Label(frame_login, text="Username:", font=fnt_btn, bg="#d9f2ff").pack(pady=5)
entry_user = tk.Entry(frame_login, font=fnt_btn)
entry_user.pack(pady=5)

tk.Label(frame_login, text="Password:", font=fnt_btn, bg="#d9f2ff").pack(pady=5)
entry_pwd = tk.Entry(frame_login, font=fnt_btn, show="*")
entry_pwd.pack(pady=5)

btn_login = tk.Button(frame_login, text="Login", font=fnt_btn, bg="#6fa3ef", fg="white",
                      padx=20, pady=10, bd=4, relief="raised", command=login)
btn_login.pack(pady=20)

btn_back = tk.Button(frame_login, text="Back", font=fnt_btn, bg="#6fa3ef", fg="white",
                     padx=20, pady=10, bd=4, relief="raised",
                     command=lambda: show_frame(frame_welcome))
btn_back.pack(pady=10)

show_frame(frame_welcome)
root.mainloop()
