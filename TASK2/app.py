import tkinter as tk
import random
import json

# Load quotes
try:
    with open("quotes.json", "r") as f:
        quotes = json.load(f)
except:
    quotes = []

def save_quotes():
    with open("quotes.json", "w") as f:
        json.dump(quotes, f)

def new_quote():
    if not quotes:
        quote_label.config(text="No quotes available")
        author_label.config(text="")
        return

    q = random.choice(quotes)
    quote_label.config(text=q["text"])
    author_label.config(text="- " + q["author"])
def add_quote():
    text = quote_entry.get()
    author = author_entry.get()

    if text != "" and author != "":
        quotes.append({"text": text, "author": author})
        save_quotes()

        quote_entry.delete(0, tk.END)
        author_entry.delete(0, tk.END)

        new_quote()

# UI
root = tk.Tk()
root.title("Quote Generator")

quote_label = tk.Label(root, text="", font=("Arial", 14))
quote_label.pack()

author_label = tk.Label(root, text="", font=("Arial", 12))
author_label.pack()

tk.Button(root, text="New Quote", command=new_quote).pack()

# Add Quote Section
tk.Label(root, text="New Quote").pack()
quote_entry = tk.Entry(root, width=40)
quote_entry.pack()

tk.Label(root, text="Author").pack()
author_entry = tk.Entry(root, width=40)
author_entry.pack()

tk.Button(root, text="Add Quote", command=add_quote).pack()

new_quote()
root.mainloop()