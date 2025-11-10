import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Student Registration")
root.geometry("800x600")
root.configure(bg="#d9f2ff")

tk.Label(root, text="Student Registration Form", font=("Arial",14,"bold"), bg="#d9f2ff").pack(pady=20)

tk.Label(root, text="Name:", bg="#d9f2ff").pack()
name = tk.Entry(root, width=40)
name.pack(pady=5)

tk.Label(root, text="Roll No:", bg="#d9f2ff").pack()
roll = tk.Entry(root, width=40)
roll.pack(pady=5)

tk.Label(root, text="Department:", bg="#d9f2ff").pack()
dept = tk.Entry(root, width=40)
dept.pack(pady=5)

hostel = tk.IntVar()
tk.Checkbutton(root, text="Hostel Resident", variable=hostel, bg="#d9f2ff").pack(pady=5)

def submit():
    info = f"Name: {name.get()}\nRoll: {roll.get()}\nDept: {dept.get()}\nHostel: {'Yes' if hostel.get() else 'No'}"
    messagebox.showinfo("Submitted", info)

tk.Button(root, text="Submit", command=submit).pack(pady=15)
root.mainloop()
