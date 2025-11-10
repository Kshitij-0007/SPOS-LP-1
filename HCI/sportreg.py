import tkinter as tk
from tkinter import font, messagebox

root = tk.Tk()
root.title("Sports Academy Registration")
root.geometry("800x600")
root.configure(bg="#d9f2ff")

fnt_title = font.Font(family="Helvetica", size=28, weight="bold")
fnt_btn = font.Font(family="Helvetica", size=16, weight="bold")

frame_welcome = tk.Frame(root, bg="#d9f2ff")
frame_form = tk.Frame(root, bg="#d9f2ff")

for frame in (frame_welcome, frame_form):
    frame.grid(row=0, column=0, sticky="nsew")

def show_frame(frame):
    frame.tkraise()

def submit_registration():
    name = entry_name.get()
    age = entry_age.get()
    sport = entry_sport.get()
    if name and age and sport:
        messagebox.showinfo("Success", f"{name} registered successfully for {sport}!")
        entry_name.delete(0, tk.END)
        entry_age.delete(0, tk.END)
        entry_sport.delete(0, tk.END)
        show_frame(frame_welcome)
    else:
        messagebox.showwarning("Error", "Please fill all fields!")

lbl_welcome = tk.Label(frame_welcome, text="Welcome to Sports Academy", font=fnt_title, bg="#d9f2ff")
lbl_welcome.pack(pady=50)

btn_register = tk.Button(frame_welcome, text="Register Now", font=fnt_btn, bg="#6fa3ef", fg="white",
                         padx=20, pady=10, bd=4, relief="raised", command=lambda: show_frame(frame_form))
btn_register.pack(pady=20, fill="x", padx=200)

lbl_form = tk.Label(frame_form, text="Sports Academy Registration Form", font=fnt_title, bg="#d9f2ff")
lbl_form.pack(pady=40)

tk.Label(frame_form, text="Name:", font=fnt_btn, bg="#d9f2ff").pack(pady=5)
entry_name = tk.Entry(frame_form, font=fnt_btn)
entry_name.pack(pady=5)

tk.Label(frame_form, text="Age:", font=fnt_btn, bg="#d9f2ff").pack(pady=5)
entry_age = tk.Entry(frame_form, font=fnt_btn)
entry_age.pack(pady=5)

tk.Label(frame_form, text="Sport:", font=fnt_btn, bg="#d9f2ff").pack(pady=5)
entry_sport = tk.Entry(frame_form, font=fnt_btn)
entry_sport.pack(pady=5)

btn_submit = tk.Button(frame_form, text="Submit Registration", font=fnt_btn, bg="#6fa3ef", fg="white",
                       padx=20, pady=10, bd=4, relief="raised", command=submit_registration)
btn_submit.pack(pady=20)

btn_back = tk.Button(frame_form, text="Back", font=fnt_btn, bg="#6fa3ef", fg="white",
                     padx=20, pady=10, bd=4, relief="raised", command=lambda: show_frame(frame_welcome))
btn_back.pack(pady=10)

show_frame(frame_welcome)
root.mainloop()
