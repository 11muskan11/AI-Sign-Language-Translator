import customtkinter as ctk
from src.gui.theme import *
from src.gui.camera_frame import CameraFrame
from src.gui.controls import ControlPanel
from src.speech.speech_engine import SpeechEngine

app = ctk.CTk()

app.geometry("1200x700")

app.title("AI Sign Language Translator")

controls=ControlPanel(app)
controls.pack(side="right",fill="y",padx=20,pady=20)

speech = SpeechEngine()

controls.speak_button.configure(
    command=lambda: speech.speak(
        controls.sentence.cget("text").replace("Sentence: ", "")
    )
)

camera = CameraFrame(app)
camera.pack(side="left", padx=20, pady=20)

camera.controls = controls
controls.set_service(camera.service)

app.mainloop()