import tkinter as tk
import json

# Load data
with open("data.json", "r") as f:
    cards = json.load(f)

index = 0

def show_card():
    question_label.config(text=cards[index]["question"])
    answer_label.config(text="")

def show_answer():
    answer_label.config(text=cards[index]["answer"])

def next_card():
    global index
    index = (index + 1) % len(cards)
    show_card()

def prev_card():
    global index
    index = (index - 1) % len(cards)
    show_card()
def save_data():
    with open("data.json", "w") as f:
        json.dump(cards, f)

def add_card():
    q = question_entry.get()
    a = answer_entry.get()

    if q != "" and a != "":
        cards.append({"question": q, "answer": a})
        save_data()

        question_entry.delete(0, tk.END)
        answer_entry.delete(0, tk.END)

        show_card()

# UI
root = tk.Tk()
root.title("Flashcard App")

question_label = tk.Label(root, text="", font=("Arial", 16))
question_label.pack()

answer_label = tk.Label(root, text="", font=("Arial", 14))
answer_label.pack()

tk.Button(root, text="Show Answer", command=show_answer).pack()
tk.Button(root, text="Next", command=next_card).pack()
tk.Button(root, text="Previous", command=prev_card).pack()
tk.Label(root, text="New Question").pack()
question_entry = tk.Entry(root, width=40)
question_entry.pack()

tk.Label(root, text="New Answer").pack()
answer_entry = tk.Entry(root, width=40)
answer_entry.pack()

tk.Button(root, text="Add Card", command=add_card).pack()
show_card()
root.mainloop()
