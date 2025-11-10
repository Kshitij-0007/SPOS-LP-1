import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Help Screen")
root.geometry("800x600")
root.configure(bg="#d9f2ff")

tk.Label(root, text="Help & Support", font=("Arial",16,"bold"), bg="#d9f2ff").pack(pady=15)

tk.Label(root, text="Frequently Asked Questions:", bg="#d9f2ff", font=("Arial",11)).pack(anchor="w", padx=40)
faq = tk.Text(root, height=6, width=70)
faq.insert(tk.END, "1. How to reset password?\n- Go to Settings → Security → Reset Password.\n\n"
                   "2. How to contact support?\n- Use the contact form below.\n\n"
                   "3. App not loading?\n- Check your internet connection or restart the app.")
faq.pack(pady=5)

tk.Label(root, text="Contact Support:", bg="#d9f2ff", font=("Arial",11)).pack(anchor="w", padx=40, pady=(10,0))
email = tk.Entry(root, width=50)
email.insert(0, "abc@example.com")
email.pack(pady=5)

subscribe = tk.IntVar()
tk.Checkbutton(root, text="Subscribe to Updates", variable=subscribe, bg="#d9f2ff").pack(pady=5)

def contact():
    e = email.get()
    sub = "Yes" if subscribe.get() else "No"
    messagebox.showinfo("Support Request Sent", f"Email: {e}\nSubscribed: {sub}\nSupport will contact you soon.")

tk.Button(root, text="Contact Support", command=contact, width=15).pack(pady=15)
root.mainloop()
