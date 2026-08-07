import pyttsx3
import threading

class SpeechEngine:

    def __init__(self):
        self.engine = pyttsx3.init()

        self.engine.setProperty("rate",150)
        self.engine.setProperty("volume",1.0)
        self.lock = threading.Lock()

    def speak(self,text):
        if not text or not text.strip():
            return

        thread = threading.Thread(target=self._speak,
                                  args=(text,),daemon=True)

        thread.start()

    def _speak(self,text):
        with self.lock:
            self.engine.say(text)
            self.engine.runAndWait()