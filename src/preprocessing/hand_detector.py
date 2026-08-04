import cv2
import mediapipe as mp
class HandDetector:
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=True,
            max_num_hands=1,
            min_detection_confidence=0.5
        )
        self.drawer= mp.solutions.drawing_utils

    def detect(self, image):
        results= self.hands.process(image)
        return results