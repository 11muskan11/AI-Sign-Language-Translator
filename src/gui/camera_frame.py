import customtkinter as ctk
from PIL import Image
import cv2

from src.realtime.camera import Camera


class CameraFrame(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        self.configure(width=700, height=500)

        self.pack_propagate(False)

        self.camera = Camera()

        self.image_label = ctk.CTkLabel(
            self,
            text=""
        )

        self.image_label.pack(expand=True)

        self.update_frame()

    def update_frame(self):

        frame = self.camera.read()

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