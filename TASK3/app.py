import tkinter as tk
import json

# Load data
try:
    with open("data.json", "r") as f:
        data = json.load(f)
except:
    data = []

# Save data
def save_data():
    with open("data.json", "w") as f:
        json.dump(data, f)

# Add new record
def add_data():
    activity = activity_entry.get()
    calories = calories_entry.get()

    if activity != "" and calories != "":
        data.append({"activity": activity, "calories": calories})
        save_data()
        display_data()

        activity_entry.delete(0, tk.END)
        calories_entry.delete(0, tk.END)

# Display data
def display_data():
    listbox.delete(0, tk.END)
    for item in data:
        listbox.insert(tk.END, f"{item['activity']} - {item['calories']} cal")

# Delete selected item
def delete_data():
    selected = listbox.curselection()
    if selected:
        index = selected[0]
        data.pop(index)
        save_data()
        display_data()

# UI
root = tk.Tk()
root.title("Fitness Tracker")

# Input fields
tk.Label(root, text="Activity").pack()
activity_entry = tk.Entry(root)
activity_entry.pack()

tk.Label(root, text="Calories").pack()
calories_entry = tk.Entry(root)
calories_entry.pack()

# Buttons
tk.Button(root, text="Add", command=add_data).pack()
tk.Button(root, text="Delete Selected", command=delete_data).pack()

# List display
listbox = tk.Listbox(root, width=40)
listbox.pack()

# Load existing data
display_data()

root.mainloop()