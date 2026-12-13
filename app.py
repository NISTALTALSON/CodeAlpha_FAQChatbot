"""Chat window for the FAQ bot. Run: python app.py"""
import tkinter as tk
from tkinter.scrolledtext import ScrolledText

from bot import FAQBot

bot = FAQBot()
root = tk.Tk()
root.title("Cybersecurity FAQ Chatbot")
root.geometry("560x620")

chat = ScrolledText(root, wrap="word", font=("Segoe UI", 11), padx=12, pady=12, state="disabled")
chat.tag_config("you", justify="right", foreground="#1d3fbf", spacing3=8)
chat.tag_config("bot", justify="left", spacing3=14)


def add(text, tag):
    chat.config(state="normal")
    chat.insert("end", text + "\n", tag)
    chat.config(state="disabled")
    chat.see("end")


def send(_event=None):
    question = entry.get().strip()
    if not question:
        return
    entry.delete(0, "end")
    answer, score = bot.reply(question)
    add("You: " + question, "you")
    add(f"Bot: {answer}  (match {score:.0%})", "bot")


bar = tk.Frame(root, padx=8, pady=8)
bar.pack(side="bottom", fill="x")
entry = tk.Entry(bar, font=("Segoe UI", 12))
entry.pack(side="left", fill="x", expand=True, ipady=4)
entry.bind("<Return>", send)
tk.Button(bar, text="Send", command=send, width=8).pack(side="left", padx=(8, 0))
chat.pack(fill="both", expand=True)

add("Bot: Hi! Ask me a cybersecurity question.", "bot")
entry.focus()
root.mainloop()
