import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Fund Transfer / Transaction")
root.geometry("800x600")
root.configure(bg="#d9f2ff")

tk.Label(root, text="Fund Transfer / Transaction", font=("Arial",16,"bold"), bg="#d9f2ff").pack(pady=15)

tk.Label(root, text="Sender Account No:", bg="#d9f2ff").pack()
sender = tk.Entry(root, width=40)
sender.pack(pady=5)

tk.Label(root, text="Receiver Account No:", bg="#d9f2ff").pack()
receiver = tk.Entry(root, width=40)
receiver.pack(pady=5)

tk.Label(root, text="Amount (₹):", bg="#d9f2ff").pack()
amount = tk.Entry(root, width=40)
amount.pack(pady=5)

tk.Label(root, text="Payment Method:", bg="#d9f2ff").pack(pady=(10,0))
upi = tk.IntVar()
tk.Checkbutton(root, text="UPI", variable=upi, onvalue=1, offvalue=0, bg="#d9f2ff").pack()
tk.Checkbutton(root, text="Net Banking", variable=upi, onvalue=2, offvalue=0, bg="#d9f2ff").pack()

tk.Label(root, text="Remarks:", bg="#d9f2ff").pack(pady=(10,0))
remarks = tk.Text(root, height=3, width=60)
remarks.pack(pady=5)

def transfer():
    s = sender.get()
    r = receiver.get()
    a = amount.get()
    m = "UPI" if upi.get() == 1 else "Net Banking" if upi.get() == 2 else "Not Selected"
    rem = remarks.get("1.0", tk.END).strip()
    if not s or not r or not a:
        messagebox.showwarning("Missing Info", "Please fill all fields!")
    else:
        messagebox.showinfo("Transaction Successful",
                            f"From: {s}\nTo: {r}\nAmount: ₹{a}\nMethod: {m}\nRemarks: {rem}")

tk.Button(root, text="Transfer", command=transfer, width=12).pack(pady=15)
root.mainloop()
