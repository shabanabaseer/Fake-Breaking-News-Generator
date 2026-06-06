from tkinter import *
import random

root = Tk()
root.title("Fake Breaking News Generator")
root.geometry("500x300")
root.configure(bg="#FFD6E8")   # Pinkish background

# Heading
title = Label(
    root,
    text="🚨 BREAKING NEWS 🚨",
    font=("Montserrat", 20, "bold"),
    bg="#FFD6E8",
    fg="#C2185B"
)
title.pack(pady=15)

# Name input
Label(
    root,
    text="What's your name?",
    font=("Montserrat", 12),
    bg="#FFD6E8"
).pack()

name_entry = Entry(root, font=("Montserrat", 12))
name_entry.pack(pady=10)

# Result label
result = Label(
    root,
    text="",
    font=("Montserrat", 14, "bold"),
    bg="#FFD6E8",
    fg="#880E4F",
    wraplength=400
)
result.pack(pady=20)

def generate_news():
    name = name_entry.get()

    headlines = [
        "has become a Python expert",
        "pushed a new project to GitHub",
        "defeated a dangerous bug",
        "started building an AI startup"
    ]

    news = random.choice(headlines)

    result.config(text=f"{name} {news}")

# Button
Button(
    root,
    text="Generate News",
    command=generate_news,
    bg="#F8BBD0",
    font=("Montserrat", 12, "bold")
).pack()

root.mainloop()