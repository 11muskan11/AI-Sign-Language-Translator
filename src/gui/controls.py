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

        self.confidence.pack()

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
            text="🔊 Speak"
        )

        self.speak_button.pack(pady=15)

        self.clear_button = ctk.CTkButton(
            self,
            text="🗑 Clear"
        )

        self.clear_button.pack(pady=10)

        self.save_button = ctk.CTkButton(
            self,
            text="💾 Save"
        )

        self.save_button.pack(pady=10)