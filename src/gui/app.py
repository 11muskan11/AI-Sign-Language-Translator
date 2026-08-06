import customtkinter as ctk

from src.gui.theme import *

from src.gui.camera_frame import CameraFrame
from src.gui.controls import ControlPanel

app = ctk.CTk()

app.geometry("1200x700")

app.title("AI Sign Language Translator")

camera = CameraFrame(app)
camera.pack(side="left", padx=20, pady=20)

controls = ControlPanel(app)
controls.pack(side="right", fill="y", padx=20, pady=20)

app.mainloop()