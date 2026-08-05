import customtkinter as ctk
from src.gui.theme import *

app = ctk.CTk()

app.title("AI Sign Language Translator")

app.geometry("1200x700")

app.resizable(False, False)

title = ctk.CTkLabel(
    app,
    text="AI Sign Language Translator",
    font=("Arial", 28, "bold")
)

title.pack(pady=20)

camera_frame = ctk.CTkFrame(
    app,
    width=800,
    height=500
)

camera_frame.pack(pady=10)

prediction = ctk.CTkLabel(
    app,
    text="Prediction : -",
    font=("Arial", 20)
)

prediction.pack()

confidence = ctk.CTkLabel(
    app,
    text="Confidence : 0%",
    font=("Arial", 18)
)

confidence.pack()

word = ctk.CTkLabel(
    app,
    text="Word :",
    font=("Arial", 18)
)

word.pack()

sentence = ctk.CTkLabel(
    app,
    text="Sentence :",
    font=("Arial", 18)
)

sentence.pack()

app.mainloop()