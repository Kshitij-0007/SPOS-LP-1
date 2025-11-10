import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Customer Feedback Form")
root.geometry("800x600")
root.configure(bg="#d9f2ff")

tk.Label(root, text="Customer Feedback Form", font=("Arial",16,"bold"), bg="#d9f2ff").pack(pady=15)

tk.Label(root, text="Name:", bg="#d9f2ff").pack()
name = tk.Entry(root, width=40)
name.pack(pady=5)

tk.Label(root, text="Email:", bg="#d9f2ff").pack()
email = tk.Entry(root, width=40)
email.pack(pady=5)

tk.Label(root, text="Food Quality:", bg="#d9f2ff").pack(pady=(10,0))
taste = tk.IntVar()
tk.Checkbutton(root, text="Good", variable=taste, onvalue=1, offvalue=0, bg="#d9f2ff").pack()
tk.Checkbutton(root, text="Needs Improvement", variable=taste, onvalue=2, offvalue=0, bg="#d9f2ff").pack()

tk.Label(root, text="Comments:", bg="#d9f2ff").pack(pady=(10,0))
feedback = tk.Text(root, height=5, width=60)
feedback.pack(pady=5)

def submit():
    user = name.get() if name.get() else "Anonymous"
    mail = email.get()
    fb = feedback.get("1.0", tk.END).strip()
    q = "Good" if taste.get()==1 else "Needs Improvement" if taste.get()==2 else "Not Given"
    messagebox.showinfo("Feedback Received",
                        f"Name: {user}\nEmail: {mail}\nFood Quality: {q}\nComments:\n{fb}")

tk.Button(root, text="Submit", command=submit, width=10).pack(pady=15)
root.mainloop()
