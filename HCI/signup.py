import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Sign Up Form")
root.geometry("800x600")
root.configure(bg="#d9f2ff")

tk.Label(root, text="Sign Up Form", font=("Arial",16,"bold"), bg="#d9f2ff").pack(pady=15)

tk.Label(root, text="Full Name:", bg="#d9f2ff").pack()
name = tk.Entry(root, width=40)
name.pack(pady=5)

tk.Label(root, text="Email:", bg="#d9f2ff").pack()
email = tk.Entry(root, width=40)
email.pack(pady=5)

tk.Label(root, text="Password:", bg="#d9f2ff").pack()
password = tk.Entry(root, width=40, show="*")
password.pack(pady=5)

terms = tk.IntVar()
tk.Checkbutton(root, text="I agree to the Terms & Conditions", variable=terms, bg="#d9f2ff").pack(pady=5)

tk.Label(root, text="Bio / About You:", bg="#d9f2ff").pack()
bio = tk.Text(root, height=3, width=60)
bio.pack(pady=5)

def signup():
    if not name.get() or not email.get() or not password.get():
        messagebox.showwarning("Error", "All fields are required!")
    elif not terms.get():
        messagebox.showwarning("Error", "Please accept the Terms & Conditions!")
    else:
        info = f"Name: {name.get()}\nEmail: {email.get()}\nBio: {bio.get('1.0', tk.END).strip()}"
        messagebox.showinfo("Registration Successful", info)

tk.Button(root, text="Sign Up", command=signup, width=10).pack(pady=15)
root.mainloop()
