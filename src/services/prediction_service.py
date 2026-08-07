import cv2

from src.preprocessing.hand_detector import HandDetector
from src.preprocessing.landmark_extractor import LandmarkExtractor
from src.realtime.predictor import Predictor
from src.realtime.stable_predictor import StablePredictor
from src.realtime.word_builder import WordBuilder
from src.realtime.sentence_builder import SentenceBuilder
from src.speech.tts import TextToSpeech
from src.utils.file_manager import FileManager

class PredictionService:

    def __init__(self):

        self.detector = HandDetector()
        self.extractor = LandmarkExtractor()

        self.predictor = Predictor()
        self.stable = StablePredictor()

        self.word_builder = WordBuilder()
        self.sentence_builder = SentenceBuilder()
        self.tts =TextToSpeech()
        self.file_manager= FileManager()

    def process(self, frame):

        results = self.detector.detect(frame)

        prediction = ""
        confidence = 0.0

        if results.multi_hand_landmarks:
            for hand in results.multi_hand_landmarks:
                self.detector.drawer.draw_landmarks(frame,hand,
                        self.detector.mp_hands.HAND_CONNECTIONS
                )

            landmarks = self.extractor.extract(results)
            prediction,confidence = self.predictor.predict(landmarks)
            prediction = self.stable.update(prediction)
            self.word_builder.update(prediction)

        return (
            frame,prediction,confidence,
            self.word_builder.get_word(),
            self.sentence_builder.get_sentence(),
        )

    def clear(self):
        self.word_builder.clear()
        self.sentence_builder.clear()
        self.stable=StablePredictor()

    def speak(self):
        text = self.sentence_builder.get_sentence()
        if self.word_builder.get_word().strip():
            if text:
                text+=" "
            text+=self.word_builder.get_word()

        self.tts.speak(text)

    def save(self):
        text = self.sentence_builder.get_sentence()
        if self.word_builder.get_word().strip():
            if text:
                text +=" "
            text +=self.word_builder.get_word()

        return self.file_manager.save_text(text)

       