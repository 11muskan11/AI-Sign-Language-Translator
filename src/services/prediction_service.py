from src.preprocessing.hand_detector import HandDetector
from src.preprocessing.landmark_extractor import LandmarkExtractor
from src.realtime.predictor import Predictor
from src.realtime.stable_predictor import StablePredictor
from src.realtime.word_builder import WordBuilder
from src.realtime.sentence_builder import SentenceBuilder


class PredictionService:

    def __init__(self):

        self.detector = HandDetector()
        self.extractor = LandmarkExtractor()

        self.predictor = Predictor()
        self.stable = StablePredictor()

        self.word_builder = WordBuilder()
        self.sentence_builder = SentenceBuilder()

    def process(self, frame):

        results = self.detector.detect(frame)

        prediction = ""

        confidence = 0

        word = self.word_builder.get_word()

        sentence = self.sentence_builder.get_sentence()

        return frame, prediction, confidence, word, sentence