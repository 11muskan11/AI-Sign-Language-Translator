import time
import customtkinter as ctk
from PIL import Image
import cv2


from src.realtime.camera import Camera
from src.services.prediction_service import PredictionService


class CameraFrame(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        self.configure(width=700, height=500)

        self.pack_propagate(False)

        self.camera = Camera()
        self.service = PredictionService()
        self.prev_time = time.time()

        if hasattr(self,"controls"):
            self.controls.set_service(self.service)

        self.image_label = ctk.CTkLabel(
            self,
            text=""
        )

        self.image_label.pack(expand=True)

        self.update_frame()

    def update_frame(self):

        frame = self.camera.read()

        if frame is None:
            if hasattr(self, "controls"):
                self.controls.status.configure(
                    text="Camera Disconnected", text_color= "red"
                ) 
                self.after(100, self.update_frame)
                return

        else:
            if hasattr(self,"controls"):
                self.controls.status.configure(
                    text="Camera Connected", text_color = "green"
                )

        frame, prediction, confidence, word, sentence = self.service.process(frame) 

        current_time= time.time()
        fps = 1/(current_time - self.prev_time)
        self.prev_time = current_time

        if hasattr(self,"controls"):

            self.controls.prediction.configure(
                text=f"Prediction: {prediction}")

            self.controls.confidence.configure(
                text=f"Confidence: {confidence*100:.2f}%"
            )

            confidence=max(0,min(confidence,1))

            self.controls.progress.set(confidence)

            self.controls.fps.configure(
                text=f"FPS: {int(fps)}"
            )

            self.controls.word.configure(text=f"Word: {word}"
            )
            self.controls.sentence.configure(text=f"Sentence: {sentence}")

        if frame is not None:

            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            image = Image.fromarray(frame)

            ctk_image = ctk.CTkImage(
                light_image=image,
                dark_image=image,
                size=(700,500)
            )

            self.image_label.configure(image=ctk_image)

            self.image_label.image = ctk_image

        self.after(10, self.update_frame)