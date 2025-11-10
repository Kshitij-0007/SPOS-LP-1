import tkinter as tk
from tkinter import font, messagebox

root = tk.Tk()
root.title("Cab Booking")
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

def submit_booking():
    name = entry_name.get()
    pickup = entry_pickup.get()
    drop = entry_drop.get()
    if name and pickup and drop:
        messagebox.showinfo("Success", f"Cab booked for {name} from {pickup} to {drop}!")
        entry_name.delete(0, tk.END)
        entry_pickup.delete(0, tk.END)
        entry_drop.delete(0, tk.END)
        show_frame(frame_welcome)
    else:
        messagebox.showwarning("Error", "Please fill all fields!")

lbl_welcome = tk.Label(frame_welcome, text="Welcome to Cab Booking", font=fnt_title, bg="#d9f2ff")
lbl_welcome.pack(pady=50)

btn_book = tk.Button(frame_welcome, text="Book a Cab", font=fnt_btn, bg="#6fa3ef", fg="white",
                     padx=20, pady=10, bd=4, relief="raised", command=lambda: show_frame(frame_form))
btn_book.pack(pady=20, fill="x", padx=200)

lbl_form = tk.Label(frame_form, text="Cab Booking Form", font=fnt_title, bg="#d9f2ff")
lbl_form.pack(pady=40)

tk.Label(frame_form, text="Name:", font=fnt_btn, bg="#d9f2ff").pack(pady=5)
entry_name = tk.Entry(frame_form, font=fnt_btn)
entry_name.pack(pady=5)

tk.Label(frame_form, text="Pickup Location:", font=fnt_btn, bg="#d9f2ff").pack(pady=5)
entry_pickup = tk.Entry(frame_form, font=fnt_btn)
entry_pickup.pack(pady=5)

tk.Label(frame_form, text="Drop Location:", font=fnt_btn, bg="#d9f2ff").pack(pady=5)
entry_drop = tk.Entry(frame_form, font=fnt_btn)
entry_drop.pack(pady=5)

btn_submit = tk.Button(frame_form, text="Book Cab", font=fnt_btn, bg="#6fa3ef", fg="white",
                       padx=20, pady=10, bd=4, relief="raised", command=submit_booking)
btn_submit.pack(pady=20)

btn_back = tk.Button(frame_form, text="Back", font=fnt_btn, bg="#6fa3ef", fg="white",
                     padx=20, pady=10, bd=4, relief="raised", command=lambda: show_frame(frame_welcome))
btn_back.pack(pady=10)

show_frame(frame_welcome)
root.mainloop()
