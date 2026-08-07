import customtkinter as ctk
class ControlPanel(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        self.configure(width=350)

        self.pack_propagate(False)

        self.prediction = ctk.CTkLabel(
            self,
            text="Prediction : -",
            font=("Arial",20,"bold")
        )

        self.prediction.pack(pady=10)

        self.confidence = ctk.CTkLabel(
            self,
            text="Confidence : 0%"
        )
        self.confidence.pack(pady=5)
        
        self.status= ctk.CTkLabel(
            self, text="Camera Connected",text_color="green",font=("Arial",14,"bold")
        )
        self.status.pack(pady=5)

        self.fps = ctk.CTkLabel(self,text="FPS : 0", font=("Arial",14))
        self.fps.pack(pady=5)

        
        self.progress = ctk.CTkProgressBar(
            self, width=250,height=18,corner_radius=10
        )
        self.progress.pack( pady=10)
        self.progress.set(0)


        self.word = ctk.CTkLabel(
            self,
            text="Word :"
        )

        self.word.pack(pady=10)

        self.sentence = ctk.CTkLabel(
            self,
            text="Sentence :"
        )

        self.sentence.pack(pady=10)

        self.speak_button = ctk.CTkButton(
            self,
            text="🔊 Speak Sentence",
            command=self.test_speak
            
        )
        self.speak_button.pack(pady=10)

        

        self.clear_button = ctk.CTkButton(
            self,
            text="🗑 Clear",
            command=self.clear
        )

        self.clear_button.pack(pady=10)

        self.save_button = ctk.CTkButton(
            self,
            text="💾 Save",
            command=self.save
        )

        self.save_button.pack(pady=10)

    def test_speak(self):
        print("speak button clicked")

    def set_service(self,service):
        self.service=service

    def speak(self):
        if hasattr(self,"service"):
            self.service.speak()

    def clear(self):

        if hasattr(self, "service"):

            self.service.clear()
            self.prediction.configure(text="Prediction : -")
            self.confidence.configure(text="Confidence : 0%")
            self.progress.set(0)
            self.word.configure(text="Word : ")
            self.sentence.configure(text="Sentence : ")

    def save(self):

        if hasattr(self, "service"):

            filepath = self.service.save()
            print(f"Saved: {filepath}")

    