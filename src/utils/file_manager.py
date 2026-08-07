import os
from datetime import datetime

class FileManager:

    def __init__(self):
        self.output_folder = "outputs"
        os.makedirs(self.output_folder, exist_ok=True)

    def save_text(self, text):

        filename = datetime.now().strftime(
            "conversation_%Y%m%d_%H%M%S.txt"
        )

        filepath = os.path.join(
            self.output_folder,
            filename
        )

        with open(filepath, "w", encoding="utf-8") as file:
            file.write("AI Sign Language Translator\n\n")
            file.write(text)

        return filepath