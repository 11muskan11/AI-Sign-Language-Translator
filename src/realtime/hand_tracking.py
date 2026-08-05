import cv2
from src.realtime.camera import Camera
from src.preprocessing.hand_detector import HandDetector

camera=Camera()
detector= HandDetector()

while True:
    frame= camera.read()
    if frame is None:
        break
    results= detector.detect(frame)

    if results.multi_hand_landmarks:
        for hand in results.multi_hand_landmarks:
            detector.draw(frame, hand)

    cv2.imshow("AI Sign Language Translator",frame)
    key= cv2.waitKey(1)
    if key== ord("q"):
        break

camera.release()
