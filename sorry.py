import tkinter as tk

# Create window
root = tk.Tk()
root.title("Sorry Mummy Papa")
root.geometry("700x500")
root.configure(bg="#ff9a9e")  # Background color

# Create frame ( pink letter box)
frame = tk.Frame(root, bg="pink", padx=40, pady=40)
frame.place(relx=0.5, rely=0.5, anchor="center")

# Title
title = tk.Label(
    frame,
    text="I Am Really Sorry Mummy & Papa",
    font=("Georgia", 20, "bold"),
    fg="#e74c3c",
    bg="white"
)
title.pack(pady=10)

# Letter text
letter_text = """
Dear Mummy and Papa,

I am truly sorry if I ever hurt you with my words or actions.
I know you always want the best for me, and sometimes I forget
how much you sacrifice for my happiness.

Thank you for your love, support, and care.
I promise to understand you better and make you proud.

Please forgive me.
I love you both so much ❤️
"""

letter = tk.Label(
    frame,
    text=letter_text,
    font=("Georgia", 14),
    fg="#333333",
    bg="white",
    justify="center"
)
letter.pack(pady=10)

# Heart label
heart = tk.Label(
    frame,
    text="❤️",
    font=("Arial", 30),
    bg="red"
)
heart.pack()

# Run window
root.mainloop()