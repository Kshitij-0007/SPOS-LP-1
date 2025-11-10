import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Online Quiz")
root.geometry("800x600")
root.configure(bg="#d9f2ff")

tk.Label(root, text="Online Quiz", font=("Arial",16,"bold"), bg="#d9f2ff").pack(pady=15)

tk.Label(root, text="Enter Your Name:", bg="#d9f2ff").pack()
name = tk.Entry(root, width=40)
name.pack(pady=5)

tk.Label(root, text="1. 2 + 2 = ?", bg="#d9f2ff", font=("Arial",11)).pack(anchor="w", padx=40, pady=(10,0))
q1 = tk.IntVar()
tk.Checkbutton(root, text="3", variable=q1, onvalue=0, offvalue=-1, bg="#d9f2ff").pack(anchor="w", padx=60)
tk.Checkbutton(root, text="4", variable=q1, onvalue=1, offvalue=-1, bg="#d9f2ff").pack(anchor="w", padx=60)

tk.Label(root, text="2. Capital of India?", bg="#d9f2ff", font=("Arial",11)).pack(anchor="w", padx=40, pady=(10,0))
q2 = tk.IntVar()
tk.Checkbutton(root, text="Mumbai", variable=q2, onvalue=0, offvalue=-1, bg="#d9f2ff").pack(anchor="w", padx=60)
tk.Checkbutton(root, text="Delhi", variable=q2, onvalue=1, offvalue=-1, bg="#d9f2ff").pack(anchor="w", padx=60)

tk.Label(root, text="3. Python is a ...", bg="#d9f2ff", font=("Arial",11)).pack(anchor="w", padx=40, pady=(10,0))
q3 = tk.IntVar()
tk.Checkbutton(root, text="Snake", variable=q3, onvalue=0, offvalue=-1, bg="#d9f2ff").pack(anchor="w", padx=60)
tk.Checkbutton(root, text="Programming Language", variable=q3, onvalue=1, offvalue=-1, bg="#d9f2ff").pack(anchor="w", padx=60)

tk.Label(root, text="Any Comments:", bg="#d9f2ff", font=("Arial",11)).pack(anchor="w", padx=40, pady=(10,0))
feedback = tk.Text(root, height=3, width=60)
feedback.pack(pady=5)

def submit():
    score = (q1.get()==1) + (q2.get()==1) + (q3.get()==1)
    user = name.get() if name.get() else "Anonymous"
    fb = feedback.get("1.0", tk.END).strip()
    messagebox.showinfo("Result", f"Name: {user}\nScore: {score}/3\nFeedback: {fb}")

tk.Button(root, text="Submit", width=10, command=submit).pack(pady=20)
root.mainloop()
