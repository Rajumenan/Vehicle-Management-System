import tkinter as tk
from tkinter import messagebox, ttk
from vehicle_backend import register_vehicle, view_all_vehicles, search_vehicle, delete_vehicle

root = tk.Tk()
root.title("Vehicle Registration System")
root.geometry("700x500")

def register():
    if not owner_name.get().strip() or not vehicle_number.get().strip() or not model.get().strip():
        messagebox.showwarning("Warning","All Fields are required!")
    result = register_vehicle(owner_name.get(), vehicle_number.get(), model.get())
    messagebox.showinfo("Registration", result)
    register_btn.cconfig(bg="green")
    root.after(1000,lambda:register_btn.config(bg="SystemButtonFace"))
    clear_entries()
    refresh_data()

def search():
    result = search_vehicle(vehicle_number.get())
    if result:
        messagebox.showinfo("Search Result", f"Owner: {result[1]}\nVehicle No: {result[2]}\nModel: {result[3]}\nDate: {result[4]}")
        search_btn.config(bg="blue")
    else:
        messagebox.showwarning("Not Found", "Vehicle not found.")

def delete():
    result = delete_vehicle(vehicle_number.get())
    messagebox.showinfo("Delete", result)
    refresh_data()

def refresh_data():
    for row in tree.get_children():
        tree.delete(row)
    for row in view_all_vehicles():
        tree.insert("", "end", values=row)

def clear_entries():
    owner_name.set("")
    vehicle_number.set("")
    model.set("")

# Entry Fie
owner_name = tk.StringVar()
vehicle_number = tk.StringVar()
model = tk.StringVar()

tk.Label(root, text="Owner Name").grid(row=0, column=0, padx=10, pady=5)
tk.Entry(root, textvariable=owner_name).grid(row=0, column=1)

tk.Label(root, text="Vehicle Number").grid(row=1, column=0, padx=10, pady=5)
tk.Entry(root, textvariable=vehicle_number).grid(row=1, column=1)

tk.Label(root, text="Vehical Type").grid(row=2, column=0, padx=10, pady=5)
tk.Entry(root, textvariable=model).grid(row=2, column=1)

# Buttons
tk.Button(root, text="Register", command=register).grid(row=3, column=0, pady=10)
tk.Button(root, text="Search", command=search).grid(row=3, column=1)
tk.Button(root, text="Delete", command=delete).grid(row=3, column=2)
tk.Button(root, text="Refresh", command=refresh_data).grid(row=3, column=3)

# Table
tree = ttk.Treeview(root, columns=("ID", "Owner", "Number", "Model", "Date"), show='headings')
for col in tree["columns"]:
    tree.heading(col, text=col)
tree.grid(row=4, column=0, columnspan=4, padx=10, pady=10)

refresh_data()

root.mainloop()
