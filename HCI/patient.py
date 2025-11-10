import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Patient Registration Form")
root.geometry("800x600")
root.configure(bg="#d9f2ff")

tk.Label(root, text="Patient Registration Form", font=("Arial",16,"bold"), bg="#d9f2ff").pack(pady=15)

tk.Label(root, text="Patient Name:", bg="#d9f2ff").pack()
name = tk.Entry(root, width=40)
name.pack(pady=5)

tk.Label(root, text="Age:", bg="#d9f2ff").pack()
age = tk.Entry(root, width=40)
age.pack(pady=5)

tk.Label(root, text="Gender:", bg="#d9f2ff").pack()
gender = tk.StringVar()
tk.Radiobutton(root, text="Male", variable=gender, value="Male", bg="#d9f2ff").pack()
tk.Radiobutton(root, text="Female", variable=gender, value="Female", bg="#d9f2ff").pack()

tk.Label(root, text="Select Department:", bg="#d9f2ff").pack(pady=(10,0))
dept = tk.Listbox(root, height=4, width=40)
for d in ["Cardiology", "Neurology", "Orthopedic", "General"]:
    dept.insert(tk.END, d)
dept.pack(pady=5)

insurance = tk.IntVar()
tk.Checkbutton(root, text="Has Health Insurance", variable=insurance, bg="#d9f2ff").pack(pady=5)

tk.Label(root, text="Symptoms / Notes:", bg="#d9f2ff").pack()
symptoms = tk.Text(root, height=3, width=60)
symptoms.pack(pady=5)

def register():
    if not name.get() or not age.get() or not gender.get():
        messagebox.showwarning("Missing Data", "Please fill all required fields!")
        return
    selected_dept = dept.get(tk.ACTIVE)
    notes = symptoms.get("1.0", tk.END).strip()
    ins = "Yes" if insurance.get() else "No"
    messagebox.showinfo("Registration Successful",
                        f"Name: {name.get()}\nAge: {age.get()}\nGender: {gender.get()}\n"
                        f"Department: {selected_dept}\nInsurance: {ins}\nNotes: {notes}")

tk.Button(root, text="Register", command=register, width=10).pack(pady=15)
root.mainloop()
